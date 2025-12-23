class GraphW:
    def __init__(self, n):
        """Initialize an n x n adjacency matrix for a weighted graph."""
        self.M = [[0] * n for _ in range(n)]  # Create an n x n matrix initialized to 0

    def insertEdge(self, s, t, w):
        """Add a weighted edge from vertex s to vertex t with weight w."""
        if s < len(self.M) and t < len(self.M):
            self.M[s][t] = w  # Set the weight in the adjacency matrix

    def delEdge(self, s, t):
        """Delete the edge from vertex s to vertex t."""
        if s < len(self.M) and t < len(self.M):
            self.M[s][t] = 0  # Remove the weight (set to 0)
            # If the graph is undirected, uncomment the next line
            # self.M[t][s] = 0  # Uncomment if you want to remove the edge in both directions

    def display(self):
        """Display the adjacency matrix of the weighted graph."""
        for row in self.M:
            print(row)

if __name__ == "__main__":
    g = GraphW(5)
    g.insertEdge(0, 1, 10)
    g.insertEdge(0, 4, 5)
    g.insertEdge(1, 3, 2)
    g.insertEdge(3, 4, 1)

    print("Weighted Graph adjacency matrix:")
    g.display()

    g.delEdge(0, 4)
    print("Weighted Graph adjacency matrix after deleting edge (0, 4):")
    g.display()
