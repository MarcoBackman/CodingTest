package strings.first_n_vowels;

import java.util.HashMap;

//Problem: https://edabit.com/challenge/ev5oH5FSzb9oF6skT

public class Solution {
    //bill.gates@microsoft.com
    //hello@email

    private static HashMap<Character, Character> vowels = new HashMap<>();

    //return invalid if actual vowel exceeds given number of occurance
    public static String solution(String str, int n) {
        //Setup vowels
        vowels.put('a', 'a');
        vowels.put('e', 'e');
        vowels.put('i', 'i');
        vowels.put('o', 'o');
        vowels.put('u', 'u');

        String occuredVowels = "";
        int acutalOccurance = 0;

        //iterate string
        for (int i = 0; i < str.length(); i++) {
            Character character = str.charAt(i);
            Object result = vowels.get(character);
            if (result != null) {
                occuredVowels += result.toString();
                acutalOccurance++;
            }

            if (acutalOccurance == n) {
                break;
            }
        }

        if (n == occuredVowels.length()) {
            return occuredVowels;
        } else {
            return "invalid";
        }
    }

    // Runs the judge against problems/strings/first_n_vowels. Nothing to edit here.
    public static void main(String[] args) {
        judge.Judge.run(Solution.class);
    }
}
