"""Test layer shared by every Python attempt.

run(solution) calls solution once per case and compares the return value with the expected one.
The cases of python/<type>/<problem>/solution.py are read from problems/<type>/<problem>/:

    visible.input.jsonl   line N = the arguments of visible case N, as a JSON array
    visible.output.jsonl  line N = the expected return value of visible case N, as JSON
    hidden.input.jsonl    same format; a failing hidden case shows its number, its verdict and the line
                          of a runtime error, never its input
    hidden.output.jsonl

A large value may be written in a compact form, anywhere inside a line:

    {"$range": [start, stop, step]}   the list of integers of range(start, stop, step); step is optional
    {"$repeat": [value, count]}       a list that holds value count times
    {"$concat": [list, list, ...]}    one list with the elements of all the lists, in order
    {"$join": [string, string, ...]}  one string made of all the strings, in order

For example {"$join": {"$repeat": ["ab", 3]}} is "ababab".
"""
import _thread
import contextlib
import copy
import io
import json
import math
import sys
import threading
import time
import traceback
from pathlib import Path

TIME_LIMIT_SECONDS = 6.0  # the Java judge allows 2 seconds for the same cases; Python gets 3 times that


def run(solution):
    if hasattr(sys.stdout, "reconfigure"):  # a console that cannot show a character prints "?" instead of failing
        sys.stdout.reconfigure(errors="replace")
    attempt =Path(sys.modules[solution.__module__].__file__).resolve()
    problem = attempt.parents[3] / "problems" / attempt.parents[1].name / attempt.parent.name
    passed = total = 0
    for kind in ("visible", "hidden"):
        inputs = _lines(problem / f"{kind}.input.jsonl")
        outputs = _lines(problem / f"{kind}.output.jsonl")
        if len(inputs) != len(outputs):
            sys.exit(f"Judge error: {kind} cases of {problem}: {len(inputs)} input lines but {len(outputs)} output lines")
        hidden_failures = {}  # (verdict, lines the error came from) -> (trace of the first such case, case numbers)
        for number, (input_line, output_line) in enumerate(zip(inputs, outputs), 1):
            expected = _expand(json.loads(output_line))
            verdict, actual, trace = _call(solution, _expand(json.loads(input_line)), quiet=kind == "hidden")
            if verdict is None and not _same(expected, actual):
                verdict = "Wrong Answer"
            total += 1
            passed += verdict is None
            if kind == "hidden":
                if verdict:
                    hidden_failures.setdefault((verdict, *trace[1:]), (trace, []))[1].append(number)
                continue
            print(f"[Visible {number}] " + ("PASS" if verdict is None else f"FAIL  {verdict}"))
            if verdict:
                print(f"    input:    {input_line}")
                print(f"    expected: {_text(expected)}")
                if verdict == "Wrong Answer":
                    print(f"    actual:   {_text(actual)}")
                for line in trace:
                    print(line)
        if kind == "hidden" and inputs:
            failed = sum(len(numbers) for _, numbers in hidden_failures.values())
            print(f"[Hidden]    {len(inputs) - failed}/{len(inputs)} passed")
            for (verdict, *_), (trace, numbers) in hidden_failures.items():
                print(f"    {verdict}: " + " ".join(f"#{number}" for number in numbers))
                for line in trace:
                    print("    " + line)
    if total == 0:
        sys.exit(f"Judge error: no cases in {problem}")
    print(f"Result: {'PASS' if passed == total else 'FAIL'} ({passed}/{total} passed)")
    sys.exit(0 if passed == total else 1)


def _lines(path):
    if not path.exists():
        return []
    return [line.strip() for line in path.read_text(encoding="utf-8-sig").splitlines() if line.strip()]


def _expand(value):
    """Replaces the compact forms $range, $repeat, $concat and $join with the values they stand for."""
    if isinstance(value, list):
        return [_expand(element) for element in value]
    if not isinstance(value, dict):
        return value
    form = next(iter(value)) if len(value) == 1 else ""
    if not form.startswith("$"):
        return {key: _expand(element) for key, element in value.items()}
    arguments = _expand(value[form])
    if form == "$range":
        return list(range(*arguments))
    if form == "$repeat":
        item, count = arguments
        if isinstance(item, (list, dict)):
            return [copy.deepcopy(item) for _ in range(count)]  # a solution may change one row without changing the rest
        return [item] * count
    if form == "$concat":
        return [element for part in arguments for element in part]
    if form == "$join":
        return "".join(arguments)
    sys.exit(f"Judge error: unknown compact form {form}")


def _call(solution, arguments, quiet):
    """Returns (verdict or None, return value, lines describing a runtime error)."""
    timer = threading.Timer(TIME_LIMIT_SECONDS, _thread.interrupt_main)  # raises KeyboardInterrupt in solution
    started = time.perf_counter()
    timer.start()
    try:
        with contextlib.redirect_stdout(io.StringIO() if quiet else sys.stdout):
            return None, _plain(solution(*arguments)), []
    except KeyboardInterrupt:
        if time.perf_counter() - started < TIME_LIMIT_SECONDS:
            raise  # Ctrl+C from the keyboard, not the timer
        return "Time Limit Exceeded", None, []
    except Exception as error:
        frames = traceback.extract_tb(error.__traceback__)[1:]  # frame 0 is this function
        message = f"{type(error).__name__}: {error}"
        if len(message) > 200:  # an error message can hold a whole input
            message = message[:200] + "..."
        trace = [f"    error:    {message}"]
        trace += [f"        at {frame.name} ({Path(frame.filename).name}:{frame.lineno}): {frame.line}" for frame in frames[-5:]]
        return f"Runtime Error ({type(error).__name__})", None, trace
    finally:
        timer.cancel()


def _plain(value):
    """Turns a return value into the shapes json.loads produces, so that the two can be compared."""
    if hasattr(value, "tolist"):  # numpy array or scalar
        value = value.tolist()
    if isinstance(value, dict):
        return {str(key): _plain(element) for key, element in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(element) for element in value]
    return value


def _same(expected, actual):
    if isinstance(expected, bool) or isinstance(actual, bool):
        return expected is actual
    if isinstance(expected, (int, float)) and isinstance(actual, (int, float)):
        if isinstance(expected, int) and isinstance(actual, int):
            return expected == actual
        return math.isclose(expected, actual, rel_tol=1e-6, abs_tol=1e-6)
    if isinstance(expected, list) and isinstance(actual, list):
        return len(expected) == len(actual) and all(map(_same, expected, actual))
    if isinstance(expected, dict) and isinstance(actual, dict):
        return expected.keys() == actual.keys() and all(_same(value, actual[key]) for key, value in expected.items())
    return expected == actual


def _text(value):
    return json.dumps(value, ensure_ascii=False, default=repr)
