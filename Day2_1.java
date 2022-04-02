import java.util.Scanner;


//Reference https://edabit.com/challenge/7r4Hz8MvJq4sbHhXB
public class Day2_1 {

    //bill.gates@microsoft.com
    //hello@email

    private static String regex = "(.+@{1}[a-zA-Z]+\\.{1}[a-zA-Z]*)";

    public static boolean isValidEmail(String email) {
        if (email.matches(regex)) {
            return true;
        }
        return false;
    }
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String emailInput = sc.nextLine();
        System.out.println(isValidEmail(emailInput));
        sc.close();
    }
}
