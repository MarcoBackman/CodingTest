package arrays.consecutive_numbers;

//Problem: https://edabit.com/challenge/Md6usCHQ7Xsj2fQi3

//Testcase new int[]{-3, -2, -1, 1, 0} on This code returns true, but website returns false.

import java.util.HashMap;

public class Solution {

    private static HashMap<Integer, Integer> map = new HashMap<Integer, Integer>();
	
	public static boolean solution(int[] arr) {
		for (int i = 0; i < arr.length; i++) {
			if (map.get(arr[i]) == null) {
				map.put(arr[i], arr[i]);
			} else {
				return false;
			}
		}
		return true;
	}

    // Runs the judge against problems/arrays/consecutive_numbers. Nothing to edit here.
    public static void main(String[] args) {
        judge.Judge.run(Solution.class);
    }
}
