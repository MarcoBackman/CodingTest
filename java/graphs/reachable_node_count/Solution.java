package graphs.reachable_node_count;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Hashtable;
import java.util.List;
import java.util.Map;

/*
 *"723" : ["145", "148"]
 *"145" : ["984", "158"]
 *"158" : []
 *"148" : []
 *"498" : ["984"]
 *"984" : []
 */

 // 723 -> 5

public class Solution {

    public static int solution(Map<String, List<String>> graph, String start) throws Exception {
        Reception reception = new Reception();

        for (Map.Entry<String, List<String>> node : graph.entrySet()) {
            reception.addNode(node.getKey(), node.getValue().toArray(new String[0]));
        }

        return reception.countOccurance(start);
    }

    // Runs the judge against problems/graphs/reachable_node_count. Nothing to edit here.
    public static void main(String[] args) {
        judge.Judge.run(Solution.class);
    }
}

class Reception {
    Hashtable<String, Node> nodes = new Hashtable<String, Node>();

    public void addNode(String number, String[] siblings) {
        Node node = new Node(number, siblings);
        nodes.put(number, node);
    }

    public int countOccurance(String number) throws Exception {
        int count = 1;

        Node target = nodes.get(number);
        if (target.isVisited()) {
            throw new Exception("Recursive!");
        }

        target.setVisited();

        if (target.isConnected()) {
            for (String sibling : target.getSiblings()) {
                count += countOccurance(sibling);
            }
        }
        return count;
    }

}

class Node {
    String number;
    ArrayList<String> siblings = new ArrayList<String>();
    boolean visiteted;

    public Node(String number, String[] siblings) {
        this.number = number;
        this.siblings = new ArrayList<String>(Arrays.asList(siblings));
    }

    public void setVisited() {
        this.visiteted = true;
    }

    public boolean isVisited() {
        return this.visiteted;
    }

    public boolean isConnected() {
        if (siblings.size() == 0) {
            return false;
        } else {
            return true;
        }
    }

    public ArrayList<String> getSiblings() {
        return this.siblings;
    }
}

class Edge {
    Edge () {

    }
}
