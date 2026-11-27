package hashing.value_frequencies;

import java.util.List;
import java.util.HashMap;
import java.util.Arrays;
import java.util.Collections;
import java.util.ArrayList;
import java.util.TreeMap;

public class Solution {

    public static List<List<Integer>> solution(List<Integer> array) {
        HashMap<Integer, Integer> frequencySet = new HashMap<Integer, Integer>();

        Collections.sort(array, Collections.reverseOrder()); //Quick sort O(nlogn)
        for (int i = 0; i < array.size(); i++) { //O(N) inputs
            int key = array.get(i);
            if (frequencySet.containsKey(key)) { //O(1)
                Integer value = frequencySet.get(key);
                frequencySet.put(key, value + 1);
            } else { //O(1)
                frequencySet.put(key, 1);
            }
        }
        
        List<List<Integer>> result = new ArrayList<List<Integer>>();
        
        TreeMap<Integer, Integer> reversedSorted = new TreeMap<>(Collections.reverseOrder()); //Red-Black tree - O(logN)
        reversedSorted.putAll(frequencySet);

        for (Integer frequency : reversedSorted.keySet()) { //O(M) where M is a types of frequencies.
            List<Integer> singleUnit = Arrays.asList(frequency, frequencySet.get(frequency));
            result.add(singleUnit);
        }
        return result;
    }

    // Runs the judge against problems/hashing/value_frequencies. Nothing to edit here.
    public static void main(String[] args) {
        judge.Judge.run(Solution.class);
    }
}
