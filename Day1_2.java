import java.io.*;
import java.util.*;
import java.util.regex.*;

public class Day1_2 {
    final static Scanner scan = new Scanner(System.in);
    final static String fileName = System.getenv("OUTPUT_PATH");
    
    /*
     * Write the regular expression in the blank space below
     */
    final static String regex = "^.$|(^.).*\\1$";
    final static Pattern pattern = Pattern.compile(regex, Pattern.MULTILINE);
    
    public static void main(String[] args) throws IOException {
        int query = Integer.parseInt(scan.nextLine());
        String[] result = new String[query];
        Arrays.fill(result, "False");
        String someString = "";
        for (int i = 0; i < query; i++) {
            someString += scan.nextLine();
        }


        final Matcher matcher = pattern.matcher(someString);

        while (matcher.find()) {
            System.out.println("Full match: " + matcher.group(0));
        }
    }
}