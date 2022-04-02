import java.util.List;
import java.util.HashMap;
import java.util.Arrays;
import java.util.Collections;
import java.util.ArrayList;
import java.util.TreeMap;

class Day1_1 {

    public static List<List<Integer>> getResult(List<Integer> array) {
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

    public static void main (String[] args) {
        List<Integer> test0 = new ArrayList<Integer>();
        List<Integer> test1 = new ArrayList<Integer>(Arrays.asList(2, 2, 5, 5, 4, 4, 6, 6, 6));
        List<Integer> test2 = new ArrayList<Integer>(Arrays.asList(1, 1, 1, 1));
        List<Integer> test3 = new ArrayList<Integer>(Arrays.asList(5, 5, 5, 1, 1, 1, 2, 3, 6));

        List<List<Integer>> result;

        result = getResult(test0);
        System.out.println(result.toString());
        result = getResult(test1);
        System.out.println(result.toString());
        result = getResult(test2);
        System.out.println(result.toString());
        result = getResult(test3);
        System.out.println(result.toString());
    }
}