package trees.post_order_parent;

import java.util.Hashtable;

public class Solution {

    public static int[] solution(int height, int[] indexes) {
        int[] solutionList = new int[indexes.length];

        Solution inst = new Solution();

        //Create full binary tree with given height
        Tree tree = inst.new Tree(height);

        //Find
        for (int i = 0; i < indexes.length; i++) {
            int result = tree.find(indexes[i]);
            solutionList[i] = result;
            System.out.print(result + " ");
        }
        System.out.println();
        return solutionList;
    }


    class Node {

        int value;
        int height;
        Node parent;
        Node leftChild;
        Node rightChild;
        boolean visiteted;
        
        public Node (int value, int height) {
            this.value = value;
            this.height = height;
        }

        public Node getParent() {
            return this.parent;
        }

        public void setParent(Node parent) {
            this.parent = parent;
        }

        public Node getLeftChild() {
            return this.leftChild;
        }

        public void setLeftChild(Node leftChild) {
            this.leftChild = leftChild;
        }

        public Node getRightChild() {
            return this.rightChild;
        }

        public void setRightChild(Node rightChild) {
            this.rightChild = rightChild;
        }

        public void setVisit() {
            this.visiteted = true;
        }

        public int getValue() {
            return this.value;
        }
    }

    class Tree {
        Node root;
        int size;
        Hashtable<Integer, Node> hashTable;

        public Tree(int height) {
            //Initialize hashtable for faster search result
            hashTable = new Hashtable<Integer, Node>();
            
            int rootIndex = (int)(Math.pow(2.0, (double)height) - 1); // 2^n - 1

            //Create root
            root = new Node(rootIndex, height);
            
            // construct tree with given value
            constructTree(height - 1, root);

            //Traverse and put into hashtable
            traverseTree(root);
        }

        public void constructTree(int height, Node parent) {
            //base case
            if (height == 0) {
                return;
            }

            int leftChildValue = parent.getValue() - (int)(Math.pow(2.0, (double)height));
            int rightChildValue = parent.getValue() -  1;
            //System.out.println("Making left: " + leftChildValue);
            //System.out.println("Making right: " + rightChildValue);
            //Link children
            Node leftChild = new Node(leftChildValue, height - 1);
            Node rightChild = new Node(rightChildValue, height - 1);

            //set parent
            leftChild.setParent(parent);
            rightChild.setParent(parent);

            parent.setLeftChild(leftChild);
            parent.setRightChild(rightChild);

            //enter left child
            constructTree(height - 1, leftChild);

            //enter right child
            constructTree(height - 1, rightChild);
        }

        public void traverseTree(Node walk) {
            //when no root is assigned
            if (walk == null) {
                return;
            }

            hashTable.put(walk.getValue(), walk);

            if (walk.leftChild != null) {
                traverseTree(walk.leftChild);
            }
            
            if (walk.rightChild != null) {
                traverseTree(walk.rightChild);
            } 
            return;
        }

        public int find(int value) {
            Node result = hashTable.get(value);
            if (result != null) {
                Node parent = result.getParent();
                if (parent == null) { //found value is parent
                    return -1;
                }
                return parent.getValue();
            } else { //No value found
                return -1;
            }
        }
    }

    // Runs the judge against problems/trees/post_order_parent. Nothing to edit here.
    public static void main(String[] args) {
        judge.Judge.run(Solution.class);
    }
}
