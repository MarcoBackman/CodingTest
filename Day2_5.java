//Problem: https://edabit.com/challenge/CKqfEowjmSTw2jsso

public class Day2_5 {
    public static String sevenBoom(int[] arr) {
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

    public static void main(String[] args) {
        System.out.println(sevenBoom(new int[]{76, 55, 44, 32}));
    }
}
