
class GraphRepresentations:
    """
    Implements different mathematical representations
    of directed and undirected graphs.
    """

    def __init__(self, vertices, edges, directed=False):
        self.vertices = vertices
        self.edges = edges
        self.directed = directed
        self.n = len(vertices)

        self.index = {
            vertex: i for i, vertex in enumerate(vertices)
        }

        for u, v in edges:
            if u not in self.index or v not in self.index:
                raise ValueError("Unknown vertex in edge.")

            if u == v:
                raise ValueError("Loops are not supported.")

    # 1. Adjacency Matrix
    def adjacency_matrix(self):
        matrix = [[0] * self.n for _ in range(self.n)]

        for u, v in self.edges:
            i = self.index[u]
            j = self.index[v]

            matrix[i][j] = 1

            if not self.directed:
                matrix[j][i] = 1

        return matrix

    # 2. Incidence Matrix
    def incidence_matrix(self):
        matrix = [
            [0] * len(self.edges)
            for _ in range(self.n)
        ]

        for j, (u, v) in enumerate(self.edges):
            i = self.index[u]
            k = self.index[v]

            if self.directed:
                matrix[i][j] = -1
                matrix[k][j] = 1
            else:
                matrix[i][j] = 1
                matrix[k][j] = 1

        return matrix

    # 3. Adjacency List
    def adjacency_list(self):
        adj = {v: [] for v in self.vertices}

        for u, v in self.edges:
            adj[u].append(v)

            if not self.directed:
                adj[v].append(u)

        return adj

    # 4. Vertex Degrees
    def degrees(self):
        matrix = self.adjacency_matrix()

        if self.directed:
            in_degrees = [
                sum(matrix[i][j] for i in range(self.n))
                for j in range(self.n)
            ]

            out_degrees = [
                sum(matrix[i])
                for i in range(self.n)
            ]

            return {
                v: {
                    "in_degree": in_degrees[i],
                    "out_degree": out_degrees[i]
                }
                for i, v in enumerate(self.vertices)
            }

        return {
            v: sum(matrix[i])
            for i, v in enumerate(self.vertices)
        }

    # 5. Display Matrix
    def display_matrix(self, matrix):
        for row in matrix:
            print(row)

    def display_all(self):
        print("\nADJACENCY MATRIX")
        self.display_matrix(self.adjacency_matrix())

        print("\nINCIDENCE MATRIX")
        self.display_matrix(self.incidence_matrix())

        print("\nADJACENCY LIST")
        print(self.adjacency_list())

        print("\nVERTEX DEGREES")
        print(self.degrees())


# Examples and tests
if __name__ == "__main__":

    vertices = ["A", "B", "C", "D"]
    edges = [
        ("A", "B"),
        ("A", "C"),
        ("B", "C"),
        ("C", "D")
    ]

    print("UNDIRECTED GRAPH")

    graph = GraphRepresentations(
        vertices, edges, directed=False
    )

    graph.display_all()

    print("\nDIRECTED GRAPH")

    directed_graph = GraphRepresentations(
        vertices, edges, directed=True
    )

    directed_graph.display_all()
