package BTreeTest;

/*
 * Problem: construct a full-binary tree in post-order and filled with post-ordering numbers starts from 1 and increments
 *  on node creation with one given infromation: tree height
 *  additional input: list of integers for the value search of the node integer and return its parent's int value
 */

public class Main {
    public static void main(String[] args) {
        Solution.solution(3, new int[]{1, 4, 7}); //3, 6, -1
        Solution.solution(4, new int[]{1, 2, 3}); //3, 3, 7
        Solution.solution(3, new int[]{7, 3, 5, 1}); //-1,7,6,3
        Solution.solution(5, new int[]{19, 14, 28}); //21,15,29
    }
}
 