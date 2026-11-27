package arrays.seven_boom;

//Problem: https://edabit.com/challenge/CKqfEowjmSTw2jsso

public class Solution {
    public static String solution(int[] arr) {
        String regex = "([0-9]*(7+)[0-9]*)";
        for (int i = 0; i < arr.length; i++) {
            String numberString = "" + arr[i];
            System.out.println(numberString);
            if (numberString.matches(regex)) {
                return "Boom!";
            }
        }
        return "there is no 7 in the array";
	}

    // Runs the judge against problems/arrays/seven_boom. Nothing to edit here.
    public static void main(String[] args) {
        judge.Judge.run(Solution.class);
    }
}
