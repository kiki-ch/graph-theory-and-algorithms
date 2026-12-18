
class GraphProperties:
    """
    Analyze mathematical properties of directed graphs
    using adjacency matrices.
    """

    def __init__(self, matrix):
        self.matrix = matrix
        self.n = len(matrix)

        if any(len(row) != self.n for row in matrix):
            raise ValueError("The adjacency matrix must be square.")

        if any(value not in (0, 1) for row in matrix for value in row):
            raise ValueError("Matrix entries must be 0 or 1.")

    # Reflexivity
    def is_reflexive(self):
        return all(
            self.matrix[i][i] == 1
            for i in range(self.n)
        )

    # Irreflexivity
    def is_irreflexive(self):
        return all(
            self.matrix[i][i] == 0
            for i in range(self.n)
        )

    # Symmetry
    def is_symmetric(self):
        return all(
            self.matrix[i][j] == self.matrix[j][i]
            for i in range(self.n)
            for j in range(self.n)
        )

    # Antisymmetry
    def is_antisymmetric(self):
        return all(
            not (
                self.matrix[i][j] == 1
                and self.matrix[j][i] == 1
            )
            for i in range(self.n)
            for j in range(self.n)
            if i != j
        )

    # Transitivity
    def is_transitive(self):
        return all(
            not (
                self.matrix[i][j] == 1
                and self.matrix[j][k] == 1
            )
            or self.matrix[i][k] == 1
            for i in range(self.n)
            for j in range(self.n)
            for k in range(self.n)
        )

    # Transitive Closure: Warshall's Algorithm
    def transitive_closure(self):
        closure = [row[:] for row in self.matrix]

        for k in range(self.n):
            for i in range(self.n):
                for j in range(self.n):
                    closure[i][j] = int(
                        closure[i][j] or
                        (closure[i][k] and closure[k][j])
                    )

        return closure

    # Reflexive-Transitive Closure
    def reflexive_transitive_closure(self):
        closure = self.transitive_closure()

        for i in range(self.n):
            closure[i][i] = 1

        return closure

    # In-degree
    def in_degrees(self):
        return [
            sum(self.matrix[i][j] for i in range(self.n))
            for j in range(self.n)
        ]

    # Out-degree
    def out_degrees(self):
        return [
            sum(self.matrix[i])
            for i in range(self.n)
        ]

    # Reachability
    def is_reachable(self, source, destination):
        if not (0 <= source < self.n and
                0 <= destination < self.n):
            raise IndexError("Invalid vertex index.")

        closure = self.transitive_closure()
        return bool(closure[source][destination])

    # Strong Connectivity
    def is_strongly_connected(self):
        if self.n == 0:
            return True

        closure = self.reflexive_transitive_closure()

        return all(
            closure[i][j] == 1
            for i in range(self.n)
            for j in range(self.n)
        )

    def display_matrix(self, matrix):
        for row in matrix:
            print(row)

    def analyze(self):
        print("Reflexive:", self.is_reflexive())
        print("Irreflexive:", self.is_irreflexive())
        print("Symmetric:", self.is_symmetric())
        print("Antisymmetric:", self.is_antisymmetric())
        print("Transitive:", self.is_transitive())

        print("\nIn-degrees:", self.in_degrees())
        print("Out-degrees:", self.out_degrees())

        print("\nTransitive Closure:")
        self.display_matrix(self.transitive_closure())

        print("\nReflexive-Transitive Closure:")
        self.display_matrix(
            self.reflexive_transitive_closure()
        )

        print("\nStrongly Connected:",
              self.is_strongly_connected())


# Example and tests
if __name__ == "__main__":

    adjacency_matrix = [
        [0, 1, 0],
        [0, 0, 1],
        [0, 0, 0]
    ]

    graph = GraphProperties(adjacency_matrix)

    graph.analyze()

    print("\nIs A reachable from C?",
          graph.is_reachable(2, 0))

    print("Is C reachable from A?",
          graph.is_reachable(0, 2))
