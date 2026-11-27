package regex.valid_email;

//Reference https://edabit.com/challenge/7r4Hz8MvJq4sbHhXB
public class Solution {

    //bill.gates@microsoft.com
    //hello@email

    private static String regex = "(.+@{1}[a-zA-Z]+\\.{1}[a-zA-Z]*)";

    public static boolean solution(String email) {
        if (email.matches(regex)) {
            return true;
        }
        return false;
    }

    // Runs the judge against problems/regex/valid_email. Nothing to edit here.
    public static void main(String[] args) {
        judge.Judge.run(Solution.class);
    }
}
