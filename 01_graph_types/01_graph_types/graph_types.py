
class Graph:
    """
    Undirected graph with optional edge weights.
    """

    def __init__(self, directed=False):
        self.directed = directed
        self.adj = {}

    def add_vertex(self, vertex):
        if vertex not in self.adj:
            self.adj[vertex] = {}

    def add_edge(self, u, v, weight=1):
        self.add_vertex(u)
        self.add_vertex(v)

        self.adj[u][v] = weight

        if not self.directed:
            self.adj[v][u] = weight

    def vertices(self):
        return list(self.adj.keys())

    def edges(self):
        result = []

        for u in self.adj:
            for v, weight in self.adj[u].items():
                if self.directed or str(u) <= str(v):
                    result.append((u, v, weight))

        return result

    def degree(self, vertex):
        if self.directed:
            raise ValueError("Use in_degree or out_degree.")

        return len(self.adj[vertex])

    def in_degree(self, vertex):
        return sum(
            1 for u in self.adj
            if vertex in self.adj[u]
        )

    def out_degree(self, vertex):
        return len(self.adj[vertex])

    def is_complete(self):
        n = len(self.adj)

        if self.directed:
            return all(
                u != v and v in self.adj[u]
                for u in self.adj
                for v in self.adj
            )

        return all(
            u == v or v in self.adj[u]
            for u in self.adj
            for v in self.adj
        )

    def is_regular(self):
        if self.directed or not self.adj:
            return False

        degrees = [self.degree(v) for v in self.adj]
        return len(set(degrees)) == 1

    def is_connected(self):
        if self.directed:
            raise ValueError("Use is_strongly_connected.")

        if not self.adj:
            return True

        start = next(iter(self.adj))
        visited = set()
        stack = [start]

        while stack:
            u = stack.pop()

            if u not in visited:
                visited.add(u)
                stack.extend(
                    v for v in self.adj[u]
                    if v not in visited
                )

        return len(visited) == len(self.adj)

    def is_strongly_connected(self):
        if not self.directed:
            raise ValueError("Graph must be directed.")

        if not self.adj:
            return True

        def reachable(start, adjacency):
            visited = set()
            stack = [start]

            while stack:
                u = stack.pop()

                if u not in visited:
                    visited.add(u)
                    stack.extend(
                        v for v in adjacency[u]
                        if v not in visited
                    )

            return visited

        start = next(iter(self.adj))

        if len(reachable(start, self.adj)) != len(self.adj):
            return False

        reverse = {v: {} for v in self.adj}

        for u in self.adj:
            for v, weight in self.adj[u].items():
                reverse[v][u] = weight

        return len(reachable(start, reverse)) == len(self.adj)

    def has_cycle(self):
        visited = set()

        if self.directed:
            visiting = set()

            def dfs(u):
                visited.add(u)
                visiting.add(u)

                for v in self.adj[u]:
                    if v not in visited:
                        if dfs(v):
                            return True
                    elif v in visiting:
                        return True

                visiting.remove(u)
                return False

            return any(
                dfs(v) for v in self.adj
                if v not in visited
            )

        def dfs(u, parent):
            visited.add(u)

            for v in self.adj[u]:
                if v not in visited:
                    if dfs(v, u):
                        return True
                elif v != parent:
                    return True

            return False

        return any(
            dfs(v, None) for v in self.adj
            if v not in visited
        )

    def is_bipartite(self):
        colors = {}

        for start in self.adj:
            if start in colors:
                continue

            colors[start] = 0
            queue = [start]

            while queue:
                u = queue.pop(0)

                for v in self.adj[u]:
                    if v == u:
                        return False

                    if v not in colors:
                        colors[v] = 1 - colors[u]
                        queue.append(v)

                    elif colors[v] == colors[u]:
                        return False

        return True

    def is_acyclic(self):
        return not self.has_cycle()

    def is_weighted(self):
        return any(
            weight != 1
            for neighbors in self.adj.values()
            for weight in neighbors.values()
        )

    def display(self):
        print("Directed:", self.directed)
        print("Vertices:", self.vertices())
        print("Edges:", self.edges())


# Examples and tests
if __name__ == "__main__":

    print("UNDIRECTED GRAPH")
    g = Graph()

    g.add_edge("A", "B")
    g.add_edge("B", "C")
    g.add_edge("C", "A")

    g.display()

    print("Complete:", g.is_complete())
    print("Regular:", g.is_regular())
    print("Connected:", g.is_connected())
    print("Bipartite:", g.is_bipartite())
    print("Has cycle:", g.has_cycle())
    print("Acyclic:", g.is_acyclic())

    print("\nDIRECTED GRAPH")
    dg = Graph(directed=True)

    dg.add_edge("A", "B")
    dg.add_edge("B", "C")
    dg.add_edge("C", "A")

    dg.display()

    print("In-degree of A:", dg.in_degree("A"))
    print("Out-degree of A:", dg.out_degree("A"))
    print("Strongly connected:", dg.is_strongly_connected())

    print("\nWEIGHTED GRAPH")
    wg = Graph()

    wg.add_edge("A", "B", 5)
    wg.add_edge("B", "C", 3)

    wg.display()
    print("Weighted:", wg.is_weighted())
