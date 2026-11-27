package strings.word_processor;

//Problem: https://edabit.com/challenge/tJNLCKPzNg3e9Whdt

public class Solution {
    public static String solution(int n, int k, String e) {
        String words[] = e.split(" ");
        String tempLine = "";
        String result = "";
        int count = 0;
		for (int i = 0; i < words.length; i++) {
            int tempCount = count + words[i].length();
            if (tempCount <= k) {

                tempLine += " " + words[i];
                count += words[i].length();
                if (i == words.length - 1) {
                    tempLine = tempLine.trim();
                    result += tempLine;
                    return result;
                }

            } else {

                if (i == words.length - 1) {
                    tempLine += "\n" + words[i];
                    tempLine = tempLine.trim();
                    result += tempLine;
                    return result;
                }

                tempLine = tempLine.trim();
                result += tempLine + "\n";


                tempLine = "";
                count = 0;
                i--;
            }
        }

        return result;
    }

    // Runs the judge against problems/strings/word_processor. Nothing to edit here.
    public static void main(String[] args) {
        judge.Judge.run(Solution.class);
    }
}
