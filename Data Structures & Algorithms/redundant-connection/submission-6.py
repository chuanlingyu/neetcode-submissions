class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        size = [1 for _ in range(len(edges) + 1)]
        par = [i for i in range(len(edges) + 1)]

        def find(x):
            if par[x] != x:
                par[x] = find(par[x])

            return par[x]

        def union(a, b):
            root_a = find(a)
            root_b = find(b)

            if root_a == root_b:
                return False

            if size[root_a] > size[root_b]:
                par[root_b] = root_a
                size[root_a] += size[root_b]

            else:
                par[root_a] = root_b
                size[root_b] += size[root_a]

            return True

        for a, b in edges:
            if not union(a, b):
                return [a, b]

        return []