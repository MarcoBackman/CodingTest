//Problem: https://edabit.com/challenge/4r33Yd2HuEireb3Sm

public class Day2_4 {

    public static int count(int n) {
        n = Math.abs(n);
        if (n / 10 > 0) {
            return 1 + count((int)(n / 10));
        } else {
            return 1;
        }
	}

    public static void main(String[] args) {
        System.out.println(count(10000));
        System.out.println(count(-314890));
        System.out.println(count(654321));
        System.out.println(count(544));
    }
}
