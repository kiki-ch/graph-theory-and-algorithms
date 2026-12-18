
class GraphOptimization:
    def __init__(self):
        self.adj = {}
        self.edges = []

    def add_vertex(self, vertex):
        if vertex not in self.adj:
            self.adj[vertex] = set()

    def add_edge(self, u, v, weight=1):
        self.add_vertex(u)
        self.add_vertex(v)

        if u != v and v not in self.adj[u]:
            self.adj[u].add(v)
            self.adj[v].add(u)
            self.edges.append((weight, u, v))

    # Kruskal's algorithm
    def kruskal(self):
        parent = {v: v for v in self.adj}
        rank = {v: 0 for v in self.adj}

        def find(v):
            if parent[v] != v:
                parent[v] = find(parent[v])
            return parent[v]

        def union(u, v):
            root_u = find(u)
            root_v = find(v)

            if root_u == root_v:
                return False

            if rank[root_u] < rank[root_v]:
                parent[root_u] = root_v
            elif rank[root_u] > rank[root_v]:
                parent[root_v] = root_u
            else:
                parent[root_v] = root_u
                rank[root_u] += 1

            return True

        mst = []
        total_weight = 0

        for weight, u, v in sorted(self.edges):
            if union(u, v):
                mst.append((u, v, weight))
                total_weight += weight

        if len(mst) != len(self.adj) - 1:
            return None, None

        return mst, total_weight

    # Prim's algorithm
    def prim(self, start=None):
        if not self.adj:
            return [], 0

        if start is None:
            start = next(iter(self.adj))

        if start not in self.adj:
            raise ValueError("Starting vertex does not exist")

        visited = {start}
        mst = []
        total_weight = 0

        while len(visited) < len(self.adj):
            candidates = [
                (weight, u, v)
                for weight, u, v in self.edges
                if (u in visited and v not in visited)
                or (v in visited and u not in visited)
            ]

            if not candidates:
                return None, None

            weight, u, v = min(candidates)

            mst.append((u, v, weight))
            total_weight += weight
            visited.add(u)
            visited.add(v)

        return mst, total_weight

    # Greedy graph coloring
    def greedy_coloring(self):
        colors = {}

        for vertex in self.adj:
            used_colors = {
                colors[neighbor]
                for neighbor in self.adj[vertex]
                if neighbor in colors
            }

            color = 0
            while color in used_colors:
                color += 1

            colors[vertex] = color

        return colors

    # Check whether two edges belong to a matching
    @staticmethod
    def is_matching(edges):
        used_vertices = set()

        for u, v in edges:
            if u in used_vertices or v in used_vertices:
                return False

            used_vertices.add(u)
            used_vertices.add(v)

        return True

    def display(self):
        print("Vertices:", list(self.adj.keys()))
        print("Edges:", self.edges)


# Example
if __name__ == "__main__":
    graph = GraphOptimization()

    graph.add_edge("A", "B", 4)
    graph.add_edge("A", "C", 2)
    graph.add_edge("B", "C", 1)
    graph.add_edge("B", "D", 5)
    graph.add_edge("C", "D", 8)
    graph.add_edge("C", "E", 10)
    graph.add_edge("D", "E", 2)

    graph.display()

    print("\nKruskal:")
    mst, weight = graph.kruskal()
    print("MST:", mst)
    print("Total weight:", weight)

    print("\nPrim:")
    mst, weight = graph.prim("A")
    print("MST:", mst)
    print("Total weight:", weight)

    print("\nGreedy Coloring:")
    print(graph.greedy_coloring())

    print("\nMatching:")
    matching = [("A", "B"), ("C", "D")]
    print(matching)
    print("Is matching:", graph.is_matching(matching))
