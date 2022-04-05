//Problem: https://edabit.com/challenge/ctWQp4tZCf7J4zmo2

import java.util.*;

public class Day4_2 {
	
	private static HashMap<Integer, Integer> gcdMap = new HashMap<Integer, Integer>();
	
    public static boolean selfConsecutive(String str) {
        for (int i = 0; i < str.length() - 1; i++) {
            if (str.charAt(i) + 1 == str.charAt(i + 1))
                return false;
        }
        return true;
    }

    public static boolean isDivisible(int length) {
        if (length % 2 != 0 && length % 3 != 0) {
            return false;
        } else {
            return true;
        }
    }

	public static void GCD(int length) {
        System.out.println(length);
		if (length <= 3) {
            gcdMap.put(1, 1);
			return;
		}
		if (length % 2 == 0) {
			int nextCD = length / 2;
			gcdMap.put(2, 2);
			gcdMap.put(nextCD, nextCD);
			GCD(nextCD);
		} 
        
        if (length % 3 == 0) {
			int nextCD = length / 3;
			gcdMap.put(3, 3);
			gcdMap.put(nextCD, nextCD);
            GCD(nextCD);
		}
	}
	
	public static boolean ascending(String str) {
        if (!isDivisible(str.length())) {
            if (selfConsecutive(str)) {
                System.out.println("Selve consecutive");
                return true;
            }
            return false;
        }

		GCD(str.length());
		
		//Check every consecutive order
		boolean consecutive = false;
		for (Map.Entry<Integer, Integer> set : gcdMap.entrySet()) {
			int axis = set.getKey();
            System.out.println(set.getValue());
			for (int i = 0; i < (str.length()/axis) - 1; i++) {
               
				String currentNumber = str.substring(i * axis, i * axis + axis );
				String nextNumber = str.substring((i+1) * axis, ((i+1) * axis) + (axis));

                System.out.println("\t"+currentNumber);
                System.out.println("\t"+nextNumber);
				if (Integer.parseInt(currentNumber) + 1 != Integer.parseInt(nextNumber)) {
					consecutive = false;
					break;
				} else {
					consecutive = true;
				}
			}
            if (consecutive) {
                System.out.println("Is consecutive");
                return true;
            }
		}
		return false;
    }
    public static void main(String[] args) {
        System.out.println(ascending("121316"));
    }
}