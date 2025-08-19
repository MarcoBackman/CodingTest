
class UnionFind:
    """A helper class for the Disjoint Set Union (DSU) data structure."""
    def __init__(self, n):
        # Initially, each node is its own parent.
        self.parent = list(range(n))
        self.rank = [1] * n

    def find(self, i):
        # Find the root of the set containing element i
        if self.parent[i] == i:
            return i
        # Path compression for efficiency
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        # Union by rank for efficiency
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j:
            if self.rank[root_i] > self.rank[root_j]:
                self.parent[root_j] = root_i
            elif self.rank[root_i] < self.rank[root_j]:
                self.parent[root_i] = root_j
            else:
                self.parent[root_j] = root_i
                self.rank[root_i] += 1
            return True # Return True if a merge happened
        return False # Return False if they were already in the same set

def find_min_cost(num_servers, connections):
    """
    Calculates the minimum cost to connect all servers using an MST algorithm.
    """
    # TODO: Implement Kruskal's algorithm
    # 1. Sort all connections by cost in non-decreasing order.
    # 2. Initialize a UnionFind structure.
    # 3. Iterate through the sorted connections. If a connection does not
    #    form a cycle, add its cost to the total and union the two servers.
    # 4. Stop when you have (num_servers - 1) edges in the MST.
    # 5. Check if all servers are connected in the end.


    total_cost = 0
    edges_count = 0

    connections = sorted(connections, key = lambda item: item[2])
    unionFind = UnionFind(num_servers)

    for server1, server2, cost in connections:
        #connection doesn't form a cycle
        if unionFind.union(server1, server2):
            total_cost += cost
            edges_count += 1
  
    if edges_count == num_servers - 1:
        return total_cost
    else:
        return -1
    

if __name__ == "__main__":
    num_servers = 5
    #server 1, server 2, cost
    connections = [
        [0, 1, 10],
        [0, 2, 6],
        [0, 3, 5],
        [1, 3, 15],
        [2, 3, 4],
        [3, 4, 2]
    ]

    min_cost = find_min_cost(num_servers, connections) #expect 21
    print(f"The minimum cost to connect all servers is: {min_cost}")