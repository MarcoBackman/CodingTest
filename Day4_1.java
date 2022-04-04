//Problem: https://edabit.com/challenge/tJNLCKPzNg3e9Whdt

public class Day4_1 {
    public static String wordprocessor(int n, int k, String e) {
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
    public static void main(String[] args) {
        System.out.println(wordprocessor(10, 7,  "hello my name is Bessie and this is my essay"));
    }
}
