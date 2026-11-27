package recursion.count_digits;

//Problem: https://edabit.com/challenge/4r33Yd2HuEireb3Sm

public class Solution {

    public static int solution(int n) {
        n = Math.abs(n);
        if (n / 10 > 0) {
            return 1 + solution((int)(n / 10));
        } else {
            return 1;
        }
	}

    // Runs the judge against problems/recursion/count_digits. Nothing to edit here.
    public static void main(String[] args) {
        judge.Judge.run(Solution.class);
    }
}
