import queue
import threading
import time
import collections
import heapq
from typing import Dict, List

class Node:
    def __init__(self, job_name : str):
        self.job_name = job_name
        self.next_nodes = []

    def add_next_node(self, node):
        self.next_nodes.append(node)

    def get_job_name(self):
        return self.job_name
    
    def get_neighbors(self):
        return self.next_nodes


def solution(graph : Dict[str, List[str]], source : str, destination : str) -> bool:
    
    #Construct node graph first
    nodes = {node_name : Node(node_name) for node_name, _ in graph.items()}

    #Connect available graph
    for node_name, values in graph.items():
        for neighbor_name in values:
            if neighbor_name not in nodes:
                nodes[neighbor_name] = Node(neighbor_name)
            nodes[node_name].next_nodes.append(nodes[neighbor_name])
        
    #Traverse until it finds the testination
    visited = set()
    stack = [nodes[source]]

    while stack:
        current_node : Node = stack.pop()

        if current_node == nodes[destination]:
            return True

        if current_node in visited:
            continue

        visited.add(nodes[source])

        for neighbor in current_node.get_neighbors():
            if neighbor not in visited:
                stack.append(neighbor)
    return False

if __name__ == "__main__":
    available_graph = {"A" : ["B", "D"], "D" : ["C"], "B": ["C"], "C" : ["E"], "E" : ["F"]}
    unavailable_graph = {"A" : ["B", "D"], "D" : ["C"], "B": ["F"], "C" : ["E"]}

    result = solution(available_graph, 'A', 'F')
    print(result)
    result = solution(unavailable_graph, 'A', 'C')
    print(result)