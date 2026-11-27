package regex.same_first_and_last_char;

public class Solution {

    /*
     * Write the regular expression in the blank space below
     */
    final static String regex = "^.$|(^.).*\\1$";

    public static boolean solution(String s) {
        return s.matches(regex);
    }

    // Runs the judge against problems/regex/same_first_and_last_char. Nothing to edit here.
    public static void main(String[] args) {
        judge.Judge.run(Solution.class);
    }
}
