import java.io.*;
import java.util.*;
import java.text.*;
import java.math.*;
import java.util.regex.*;

public class Day1_2 {
    final static Scanner scan = new Scanner(System.in);
    final static String fileName = System.getenv("OUTPUT_PATH");
    
    /*
     * Write the regular expression in the blank space below
     */
    final static String regularExpression = "^[A-Za-z]$|^([a-z])[a-z]*\1$|^([A-Z])[A-Z]*\1$";
    
    public static void main(String[] args) throws IOException {
        int query = Integer.parseInt(scan.nextLine());
        String[] result = new String[query];
        Arrays.fill(result, "False");
        
        for (int i = 0; i < query; i++) {
            String someString = scan.nextLine();
            
            if (someString.matches(regularExpression)) {
                System.out.println(regularExpression);
            }
        }
    }
}