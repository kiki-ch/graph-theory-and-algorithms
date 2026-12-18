class SimpleGraph:
    """
    Represents a simple undirected graph.
    A simple graph has no loops and no multiple edges.
    """

    def __init__(self):
        self.vertices = set()
        self.edges = set()

    def add_vertex(self, vertex):
        self.vertices.add(vertex)

    def add_edge(self, u, v):
        if u == v:
            raise ValueError("Loops are not allowed.")

        self.vertices.update([u, v])
        self.edges.add(frozenset([u, v]))

    def display(self):
        print("Vertices:", self.vertices)
        print("Edges:", self.edges)
