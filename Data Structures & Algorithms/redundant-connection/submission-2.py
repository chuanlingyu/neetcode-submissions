class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        size = [1] * (n + 1)
        parent = [i for i in range(n + 1)]

        def find(a):
            if parent[a] != a:
                parent[a] = find(parent[a])

            return parent[a]

        def union(a, b):
            root_a = find(a)
            root_b = find(b)

            if root_a == root_b:
                return False

            elif size[root_a] >= size[root_b]:
                parent[root_b] = root_a
                size[root_a] += size[root_b]

            else:
                parent[root_a] = root_b
                size[root_b] = size[root_a]

            return True

        for a, b in edges:
            if not union(a, b):
                return [a, b]

        return []