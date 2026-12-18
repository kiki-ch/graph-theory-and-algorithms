
class GraphProblems:
    def __init__(self):
        self.adj = {}

    def add_vertex(self, vertex):
        if vertex not in self.adj:
            self.adj[vertex] = set()

    def add_edge(self, u, v):
        self.add_vertex(u)
        self.add_vertex(v)

        if u != v:
            self.adj[u].add(v)
            self.adj[v].add(u)

    def degree(self, vertex):
        return len(self.adj[vertex])

    # Check if the graph is connected
    def is_connected(self):
        if not self.adj:
            return True

        start = next(iter(self.adj))
        visited = set()
        stack = [start]

        while stack:
            vertex = stack.pop()

            if vertex not in visited:
                visited.add(vertex)
                stack.extend(self.adj[vertex] - visited)

        return len(visited) == len(self.adj)

    # Check if the graph has a cycle
    def has_cycle(self):
        visited = set()

        def dfs(vertex, parent):
            visited.add(vertex)

            for neighbor in self.adj[vertex]:
                if neighbor not in visited:
                    if dfs(neighbor, vertex):
                        return True
                elif neighbor != parent:
                    return True

            return False

        for vertex in self.adj:
            if vertex not in visited:
                if dfs(vertex, None):
                    return True

        return False

    # Check if the graph is Eulerian
    def is_eulerian(self):
        if not self.is_connected():
            return False

        return all(self.degree(v) % 2 == 0 for v in self.adj)

    # Check if the graph has an Eulerian path
    def has_eulerian_path(self):
        if not self.is_connected():
            return False

        odd_vertices = sum(
            self.degree(v) % 2 != 0 for v in self.adj
        )

        return odd_vertices in (0, 2)

    # Check if the graph is Hamiltonian
    def is_hamiltonian(self):
        vertices = list(self.adj)
        n = len(vertices)

        if n < 3 or not self.is_connected():
            return False

        start = vertices[0]

        def search(current, visited):
            if len(visited) == n:
                return start in self.adj[current]

            for neighbor in self.adj[current]:
                if neighbor not in visited:
                    visited.add(neighbor)

                    if search(neighbor, visited):
                        return True

                    visited.remove(neighbor)

            return False

        return search(start, {start})

    # Check if the graph is a tree
    def is_tree(self):
        if not self.adj:
            return False

        return self.is_connected() and not self.has_cycle()

    def display(self):
        for vertex in self.adj:
            print(vertex, ":", sorted(self.adj[vertex]))


# Example
if __name__ == "__main__":
    graph = GraphProblems()

    graph.add_edge(1, 2)
    graph.add_edge(2, 3)
    graph.add_edge(3, 4)
    graph.add_edge(4, 1)

    graph.display()

    print("Connected:", graph.is_connected())
    print("Has cycle:", graph.has_cycle())
    print("Eulerian:", graph.is_eulerian())
    print("Eulerian path:", graph.has_eulerian_path())
    print("Hamiltonian:", graph.is_hamiltonian())
    print("Tree:", graph.is_tree())
