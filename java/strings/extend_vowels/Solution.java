package strings.extend_vowels;

import java.util.HashMap;

//Problem: https://edabit.com/challenge/EFFCkmQcYTFkt3FxC

public class Solution {

    private static HashMap<Character, Character> vowelSet = new HashMap<Character, Character>();

    public static String solution(String w, int n) {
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

    // Runs the judge against problems/strings/extend_vowels. Nothing to edit here.
    public static void main(String[] args) {
        judge.Judge.run(Solution.class);
    }
}
