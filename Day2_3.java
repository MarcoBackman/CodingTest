import java.util.HashMap;

//Problem: https://edabit.com/challenge/EFFCkmQcYTFkt3FxC

public class Day2_3 {

    private static HashMap<Character, Character> vowelSet = new HashMap<Character, Character>();

    public static String extendVowels(String w, int n) {
        //Problem states to return invalid on 0 or lower. However, the testcases shows that 0 have to be a valid input as well
        if (n < 0) {
            return "invalid";
        }

        //Assign vowels
        vowelSet.put('a', 'a');
        vowelSet.put('e', 'e');
        vowelSet.put('i', 'i');
        vowelSet.put('o', 'o');
        vowelSet.put('u', 'u');

        String newString = "";

        for (int i = 0; i < w.length(); i++) {
            Character character = w.charAt(i);
            if (vowelSet.get(Character.toLowerCase(character)) != null) {
                for (int j = 0; j < n; j++) {
                    newString += character;
                }
            }
            newString += character;
        }
        return newString;   
    }

    public static void main(String[] args) {
        System.out.println(extendVowels("Xavier", 6));
        System.out.println(extendVowels("Edabit", 3));
    }
}
