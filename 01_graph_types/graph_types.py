
class Graph:
    def __init__(self, directed=False):
        self.directed = directed
        self.adj = {}

    def add_vertex(self, vertex):
        if vertex not in self.adj:
            self.adj[vertex] = set()

    def add_edge(self, u, v):
        self.add_vertex(u)
        self.add_vertex(v)

        self.adj[u].add(v)

        if not self.directed:
            self.adj[v].add(u)

    def vertices(self):
        return list(self.adj.keys())

    def edges(self):
        result = []

        for u in self.adj:
            for v in self.adj[u]:
                if self.directed or (v, u) not in result:
                    result.append((u, v))

        return result

    def degree(self, vertex):
        return len(self.adj[vertex])

    def in_degree(self, vertex):
        return sum(vertex in neighbors for neighbors in self.adj.values())

    def out_degree(self, vertex):
        return len(self.adj[vertex])

    def is_complete(self):
        n = len(self.adj)

        for vertex in self.adj:
            if self.directed:
                if len(self.adj[vertex]) != n - 1:
                    return False
            elif len(self.adj[vertex]) != n - 1:
                return False

        return True

    def is_regular(self):
        degrees = [self.degree(v) for v in self.adj]

        return len(set(degrees)) <= 1

    def display(self):
        for vertex in self.adj:
            print(vertex, ":", sorted(self.adj[vertex]))


# Example: Undirected graph
if __name__ == "__main__":
    graph = Graph()

    graph.add_edge(1, 2)
    graph.add_edge(2, 3)
    graph.add_edge(3, 1)

    print("Vertices:", graph.vertices())
    print("Edges:", graph.edges())
    print("Degrees:", {v: graph.degree(v) for v in graph.vertices()})
    print("Complete:", graph.is_complete())
    print("Regular:", graph.is_regular())

    graph.display()
