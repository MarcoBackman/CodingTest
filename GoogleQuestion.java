import java.util.ArrayList;
import java.util.Arrays;
import java.util.Hashtable;

/*
 *"723" : ["145", "148"]
 *"145" : ["984", "158"]
 *"158" : []
 *"148" : []
 *"498" : ["984"]
 *"984" : []
 */

 // 723 -> 5

public class GoogleQuestion {

    public static void main(String[] args) {
        Reception reception = new Reception();

        reception.addNode("723", new String[] {"145", "148"});
        reception.addNode("145", new String[] {"158"});
        reception.addNode("158", new String[] {"498"});
        reception.addNode("148", new String[] {});
        reception.addNode("498", new String[] {"984"});
        reception.addNode("984", new String[] {});

        try {
            System.out.println(reception.countOccurance("723"));
        } catch (Exception e) {
            e.printStackTrace();
        }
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