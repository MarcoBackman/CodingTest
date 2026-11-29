from __future__ import annotations  # 클래스 안에서 Node 타입 힌트를 쓰기 위해 필요

from typing import Dict, List, Optional
from collections import defaultdict

class Node:
    def __init__(self, number: int):
        self.is_root = False
        self.number: int = number
        self.left: Optional[Node] = None
        self.right: Optional[Node] = None

    def set_left(self, left: Node):
        self.left = left

    def set_right(self, right: Node):
        self.right = right

    def set_is_root(self):
        self.is_root = True

def create_tree(height):

    if height <= 1:
        return -1

    counter = 0

    def build_tree(h):
        nonlocal counter
        if h == 1: #leaf
            counter += 1
            return Node(counter)

        #left
        left = build_tree(h - 1)
        #right
        right = build_tree(h - 1)
        
        counter += 1
        
        #middle
        node = Node(counter)
        node.left = left
        node.right = right
        return node

    return build_tree(height)


def solution(height: int, indexes: List[int]) -> List[int]:
    root = create_tree(height)

    node_map = defaultdict(int) #key - number, value - parent node
    stack = [root]

    #post order traverse 하면서 map에 등록
    next_node: Node = None
    while stack:
        next_node = stack.pop()

        if next_node.left:
            node_map[next_node.left.number] = next_node.number
            stack.append(next_node.left)
        if next_node.right:
            node_map[next_node.right.number] = next_node.number
            stack.append(next_node.right)


    return [node_map.get(index, -1) for index in indexes]
        


if __name__ == "__main__":  # Runs the judge against problems/trees/post_order_parent. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
