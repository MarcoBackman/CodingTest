package judge;

import java.io.IOException;
import java.io.OutputStream;
import java.io.PrintStream;
import java.lang.reflect.Array;
import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.lang.reflect.Modifier;
import java.lang.reflect.ParameterizedType;
import java.lang.reflect.Type;
import java.math.BigDecimal;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.Collection;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.FutureTask;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

/**
 * Test layer shared by every Java attempt.
 *
 * Judge.run(Solution.class) calls the static method named "solution" once per case and compares
 * the return value with the expected one. The cases of package "type.problem" are read from
 * problems/type/problem/:
 *
 *   visible.input.jsonl   line N = the arguments of visible case N, as a JSON array
 *   visible.output.jsonl  line N = the expected return value of visible case N, as JSON
 *   hidden.input.jsonl    same format; a failing hidden case shows its number, its verdict and the line
 *                         of a runtime error, never its input
 *   hidden.output.jsonl
 *
 * A large value may be written in a compact form, anywhere inside a line:
 *
 *   {"$range": [start, stop, step]}   the list of integers of Python's range(start, stop, step); step is optional
 *   {"$repeat": [value, count]}       a list that holds value count times
 *   {"$concat": [list, list, ...]}    one list with the elements of all the lists, in order
 *   {"$join": [string, string, ...]}  one string made of all the strings, in order
 *
 * For example {"$join": {"$repeat": ["ab", 3]}} is "ababab".
 */
public final class Judge {

    private static final long TIME_LIMIT_MS = 2000;
    private static final long STACK_BYTES = 256L << 20; // room for deep recursion, as on judge platforms

    private static final PrintStream OUT = System.out;

    private record Result(String verdict, Object value, List<String> trace) {
    }

    /** Hidden cases that failed the same way: the trace of the first of them and the numbers of all of them. */
    private record Failure(List<String> trace, List<String> numbers) {
    }

    private Judge() {
    }

    public static void run(Class<?> solutionClass) {
        boolean passed = false;
        try {
            passed = judge(solutionClass);
        } catch (IOException | RuntimeException e) {
            OUT.println("Judge error: " + e.getMessage());
        }
        System.exit(passed ? 0 : 1); // also ends a solution thread that is still running after a time-out
    }

    private static boolean judge(Class<?> solutionClass) throws IOException {
        Method method = null;
        for (Method candidate : solutionClass.getDeclaredMethods()) {
            if (candidate.getName().equals("solution") && Modifier.isStatic(candidate.getModifiers())) {
                method = candidate;
            }
        }
        if (method == null) {
            throw new IllegalStateException("no static method named \"solution\" in " + solutionClass.getName());
        }
        method.setAccessible(true);

        Path problem = problemDirectory(solutionClass);
        int passed = 0;
        int total = 0;
        for (String kind : new String[] {"visible", "hidden"}) {
            List<String> inputs = lines(problem.resolve(kind + ".input.jsonl"));
            List<String> outputs = lines(problem.resolve(kind + ".output.jsonl"));
            if (inputs.size() != outputs.size()) {
                throw new IllegalStateException(kind + " cases of " + problem + ": " + inputs.size()
                        + " input lines but " + outputs.size() + " output lines");
            }
            boolean hidden = kind.equals("hidden");
            if (hidden) {
                System.setOut(new PrintStream(OutputStream.nullOutputStream())); // debug prints stay out of hidden cases
            }
            // verdict followed by the lines the error came from -> the hidden cases that failed that way
            Map<List<String>, Failure> hiddenFailures = new LinkedHashMap<>();
            for (int i = 0; i < inputs.size(); i++) {
                Object expected = expand(Json.parse(outputs.get(i)));
                Result result = call(method, inputs.get(i));
                String verdict = result.verdict();
                if (verdict == null && !same(expected, result.value())) {
                    verdict = "Wrong Answer";
                }
                total++;
                if (verdict == null) {
                    passed++;
                }
                if (hidden) {
                    if (verdict != null) {
                        List<String> trace = result.trace();
                        List<String> way = new ArrayList<>(List.of(verdict));
                        way.addAll(trace.subList(Math.min(1, trace.size()), trace.size())); // line 0 is the message
                        hiddenFailures.computeIfAbsent(way, key -> new Failure(trace, new ArrayList<>()))
                                .numbers().add("#" + (i + 1));
                    }
                    continue;
                }
                OUT.println("[Visible " + (i + 1) + "] " + (verdict == null ? "PASS" : "FAIL  " + verdict));
                if (verdict != null) {
                    OUT.println("    input:    " + inputs.get(i));
                    OUT.println("    expected: " + Json.text(expected));
                    if (verdict.equals("Wrong Answer")) {
                        OUT.println("    actual:   " + Json.text(result.value()));
                    }
                    result.trace().forEach(OUT::println);
                }
            }
            if (hidden && !inputs.isEmpty()) {
                int failed = hiddenFailures.values().stream().mapToInt(failure -> failure.numbers().size()).sum();
                OUT.println("[Hidden]    " + (inputs.size() - failed) + "/" + inputs.size() + " passed");
                hiddenFailures.forEach((way, failure) -> {
                    OUT.println("    " + way.get(0) + ": " + String.join(" ", failure.numbers()));
                    failure.trace().forEach(line -> OUT.println("    " + line));
                });
            }
        }
        if (total == 0) {
            throw new IllegalStateException("no cases in " + problem);
        }
        OUT.println("Result: " + (passed == total ? "PASS" : "FAIL") + " (" + passed + "/" + total + " passed)");
        return passed == total;
    }

    /** Package "type.problem" maps to problems/type/problem, looked up from the working directory upwards. */
    private static Path problemDirectory(Class<?> solutionClass) {
        String relative = "problems/" + solutionClass.getPackageName().replace('.', '/');
        Path start = Paths.get("").toAbsolutePath();
        for (Path directory = start; directory != null; directory = directory.getParent()) {
            if (Files.isDirectory(directory.resolve(relative))) {
                return directory.resolve(relative);
            }
        }
        throw new IllegalStateException("cannot find " + relative + " in " + start + " or above it");
    }

    private static List<String> lines(Path file) throws IOException {
        List<String> lines = new ArrayList<>();
        if (Files.exists(file)) {
            for (String line : Files.readAllLines(file)) {
                if (!line.isBlank()) {
                    lines.add(line.strip());
                }
            }
        }
        return lines;
    }

    private static Result call(Method method, String inputLine) {
        List<?> json = (List<?>) expand(Json.parse(inputLine));
        Type[] types = method.getGenericParameterTypes();
        if (json.size() != types.length) {
            throw new IllegalStateException("the case has " + json.size() + " arguments but solution takes "
                    + types.length + ": " + inputLine);
        }
        Object[] arguments = new Object[types.length];
        for (int i = 0; i < types.length; i++) {
            arguments[i] = convert(json.get(i), types[i]);
        }

        FutureTask<Object> task = new FutureTask<>(() -> method.invoke(null, arguments));
        Thread thread = new Thread(null, task, "solution", STACK_BYTES);
        thread.setDaemon(true);
        thread.start();
        try {
            return new Result(null, normalize(task.get(TIME_LIMIT_MS, TimeUnit.MILLISECONDS)), List.of());
        } catch (TimeoutException e) {
            // ponytail: Java cannot stop the thread, so it keeps one core busy until the judge exits.
            // Run each case in its own process if that ever distorts the timing of later cases.
            return new Result("Time Limit Exceeded", null, List.of());
        } catch (ExecutionException e) {
            Throwable cause = e.getCause() instanceof InvocationTargetException ? e.getCause().getCause() : e.getCause();
            List<String> trace = new ArrayList<>();
            String message = String.valueOf(cause);
            if (message.length() > 200) { // an error message can hold a whole input
                message = message.substring(0, 200) + "...";
            }
            trace.add("    error:    " + message);
            for (StackTraceElement frame : cause.getStackTrace()) {
                if (frame.getClassName().contains(".reflect.") || trace.size() > 5) {
                    break;
                }
                trace.add("        at " + frame);
            }
            return new Result("Runtime Error (" + cause.getClass().getSimpleName() + ")", null, trace);
        } catch (InterruptedException e) {
            throw new IllegalStateException(e);
        }
    }

    /** Replaces the compact forms $range, $repeat, $concat and $join with the values they stand for. */
    private static Object expand(Object json) {
        if (json instanceof List<?> list) {
            List<Object> expanded = new ArrayList<>();
            for (Object element : list) {
                expanded.add(expand(element));
            }
            return expanded;
        }
        if (!(json instanceof Map<?, ?> map)) {
            return json;
        }
        String form = map.size() == 1 ? map.keySet().iterator().next().toString() : "";
        if (!form.startsWith("$")) {
            Map<String, Object> expanded = new LinkedHashMap<>();
            map.forEach((key, value) -> expanded.put(key.toString(), expand(value)));
            return expanded;
        }
        List<?> arguments = (List<?>) expand(map.get(form));
        List<Object> values = new ArrayList<>();
        switch (form) {
            case "$range" -> {
                long stop = number(arguments.get(1)).longValue();
                long step = arguments.size() > 2 ? number(arguments.get(2)).longValue() : 1;
                for (long value = number(arguments.get(0)).longValue(); step > 0 ? value < stop : value > stop; value += step) {
                    values.add(value);
                }
            }
            case "$repeat" -> {
                int count = number(arguments.get(1)).intValue();
                for (int i = 0; i < count; i++) {
                    values.add(arguments.get(0));
                }
            }
            case "$concat" -> {
                for (Object part : arguments) {
                    values.addAll((List<?>) part);
                }
            }
            case "$join" -> {
                StringBuilder joined = new StringBuilder();
                arguments.forEach(joined::append);
                return joined.toString();
            }
            default -> throw new IllegalStateException("unknown compact form " + form);
        }
        return values;
    }

    /** Turns a parsed JSON value into the declared parameter type. */
    private static Object convert(Object json, Type type) {
        if (type instanceof ParameterizedType generic) {
            Type[] parameters = generic.getActualTypeArguments();
            if (Map.class.isAssignableFrom((Class<?>) generic.getRawType())) {
                Map<Object, Object> map = new LinkedHashMap<>();
                ((Map<?, ?>) json).forEach((key, value) -> map.put(convert(key, parameters[0]), convert(value, parameters[1])));
                return map;
            }
            Collection<Object> collection =
                    Set.class.isAssignableFrom((Class<?>) generic.getRawType()) ? new LinkedHashSet<>() : new ArrayList<>();
            for (Object element : (List<?>) json) {
                collection.add(convert(element, parameters[0]));
            }
            return collection;
        }
        Class<?> target = (Class<?>) type;
        if (json == null) {
            return null;
        }
        if (target.isArray()) {
            List<?> list = (List<?>) json;
            Object array = Array.newInstance(target.getComponentType(), list.size());
            for (int i = 0; i < list.size(); i++) {
                Array.set(array, i, convert(list.get(i), target.getComponentType()));
            }
            return array;
        }
        if (target == int.class || target == Integer.class) {
            return number(json).intValue();
        }
        if (target == long.class || target == Long.class) {
            return number(json).longValue();
        }
        if (target == double.class || target == Double.class) {
            return number(json).doubleValue();
        }
        if (target == char.class || target == Character.class) {
            return ((String) json).charAt(0);
        }
        return json; // String, boolean, Object
    }

    private static Number number(Object json) {
        return json instanceof Number number ? number : new BigDecimal((String) json); // a map key arrives as a string
    }

    /** Turns a return value into the shapes the JSON reader produces, so that the two can be compared. */
    private static Object normalize(Object value) {
        if (value == null || value instanceof String || value instanceof Boolean) {
            return value;
        }
        if (value instanceof Character) {
            return value.toString();
        }
        if (value instanceof Float || value instanceof Double) {
            return ((Number) value).doubleValue();
        }
        if (value instanceof Number number) {
            return number.longValue();
        }
        if (value.getClass().isArray()) {
            List<Object> list = new ArrayList<>();
            for (int i = 0; i < Array.getLength(value); i++) {
                list.add(normalize(Array.get(value, i)));
            }
            return list;
        }
        if (value instanceof Collection<?> collection) {
            List<Object> list = new ArrayList<>();
            for (Object element : collection) {
                list.add(normalize(element));
            }
            return list;
        }
        if (value instanceof Map<?, ?> map) {
            Map<String, Object> plain = new LinkedHashMap<>();
            map.forEach((key, element) -> plain.put(String.valueOf(key), normalize(element)));
            return plain;
        }
        return value.toString();
    }

    private static boolean same(Object expected, Object actual) {
        if (expected instanceof Number a && actual instanceof Number b) {
            if (expected instanceof Long && actual instanceof Long) {
                return expected.equals(actual);
            }
            double x = a.doubleValue();
            double y = b.doubleValue();
            return Math.abs(x - y) <= 1e-6 * Math.max(1, Math.max(Math.abs(x), Math.abs(y)));
        }
        if (expected instanceof List<?> a && actual instanceof List<?> b) {
            if (a.size() != b.size()) {
                return false;
            }
            for (int i = 0; i < a.size(); i++) {
                if (!same(a.get(i), b.get(i))) {
                    return false;
                }
            }
            return true;
        }
        if (expected instanceof Map<?, ?> a && actual instanceof Map<?, ?> b) {
            if (!a.keySet().equals(b.keySet())) {
                return false;
            }
            for (Object key : a.keySet()) {
                if (!same(a.get(key), b.get(key))) {
                    return false;
                }
            }
            return true;
        }
        return Objects.equals(expected, actual);
    }

    /** Minimal JSON reader and writer: objects, arrays, strings, numbers, true, false, null. */
    private static final class Json {
        private final String text;
        private int at;

        private Json(String text) {
            this.text = text;
        }

        static Object parse(String text) {
            Json json = new Json(text);
            Object value = json.value();
            json.blanks();
            if (json.at < text.length()) {
                throw json.error("unexpected text");
            }
            return value;
        }

        private Object value() {
            blanks();
            if (at >= text.length()) {
                throw error("unexpected end");
            }
            char c = text.charAt(at);
            if (c == '"') {
                return string();
            }
            if (c == '[') {
                at++;
                List<Object> list = new ArrayList<>();
                if (!next(']')) {
                    do {
                        list.add(value());
                    } while (next(','));
                    expect(']');
                }
                return list;
            }
            if (c == '{') {
                at++;
                Map<String, Object> map = new LinkedHashMap<>();
                if (!next('}')) {
                    do {
                        blanks();
                        String key = string();
                        expect(':');
                        map.put(key, value());
                    } while (next(','));
                    expect('}');
                }
                return map;
            }
            for (String word : new String[] {"true", "false", "null"}) {
                if (text.startsWith(word, at)) {
                    at += word.length();
                    return word.equals("null") ? null : Boolean.valueOf(word);
                }
            }
            int start = at;
            while (at < text.length() && "+-.eE0123456789".indexOf(text.charAt(at)) >= 0) {
                at++;
            }
            String number = text.substring(start, at);
            try {
                if (number.matches("-?\\d+")) {
                    return Long.valueOf(number);
                }
                return Double.valueOf(number);
            } catch (NumberFormatException e) {
                throw error("not a JSON value");
            }
        }

        private String string() {
            if (at >= text.length() || text.charAt(at) != '"') {
                throw error("expected a string");
            }
            StringBuilder out = new StringBuilder();
            for (at++; at < text.length(); at++) {
                char c = text.charAt(at);
                if (c == '"') {
                    at++;
                    return out.toString();
                }
                if (c != '\\') {
                    out.append(c);
                    continue;
                }
                if (++at >= text.length()) {
                    break;
                }
                switch (text.charAt(at)) {
                    case 'n' -> out.append('\n');
                    case 't' -> out.append('\t');
                    case 'r' -> out.append('\r');
                    case 'b' -> out.append('\b');
                    case 'f' -> out.append('\f');
                    case 'u' -> {
                        out.append((char) Integer.parseInt(text.substring(at + 1, at + 5), 16));
                        at += 4;
                    }
                    default -> out.append(text.charAt(at)); // \" \\ \/
                }
            }
            throw error("unterminated string");
        }

        private void blanks() {
            while (at < text.length() && Character.isWhitespace(text.charAt(at))) {
                at++;
            }
        }

        private boolean next(char c) {
            blanks();
            if (at < text.length() && text.charAt(at) == c) {
                at++;
                return true;
            }
            return false;
        }

        private void expect(char c) {
            if (!next(c)) {
                throw error("expected '" + c + "'");
            }
        }

        private IllegalStateException error(String message) {
            return new IllegalStateException("bad JSON, " + message + " at column " + (at + 1) + ": " + text);
        }

        static String text(Object value) {
            if (value instanceof String string) {
                StringBuilder out = new StringBuilder("\"");
                for (char c : string.toCharArray()) {
                    switch (c) {
                        case '"' -> out.append("\\\"");
                        case '\\' -> out.append("\\\\");
                        case '\n' -> out.append("\\n");
                        case '\t' -> out.append("\\t");
                        case '\r' -> out.append("\\r");
                        default -> out.append(c);
                    }
                }
                return out.append('"').toString();
            }
            if (value instanceof List<?> list) {
                List<String> parts = new ArrayList<>();
                for (Object element : list) {
                    parts.add(text(element));
                }
                return "[" + String.join(", ", parts) + "]";
            }
            if (value instanceof Map<?, ?> map) {
                List<String> parts = new ArrayList<>();
                map.forEach((key, element) -> parts.add(text(String.valueOf(key)) + ": " + text(element)));
                return "{" + String.join(", ", parts) + "}";
            }
            return String.valueOf(value);
        }
    }
}
