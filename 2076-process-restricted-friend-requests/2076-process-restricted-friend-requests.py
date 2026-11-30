from collections import defaultdict

class DisjointUnion:
    def __init__(self, n: int):
        self.parent = list(range(n))

    def find(self, i: int) -> int:
        while self.parent[i] != i:
            # Rewrite to a 1-level tree for fast lookups
            self.parent[i] = self.parent[self.parent[i]]
            i = self.parent[i]
        return i
    
    def unite(self, i: int, j: int) -> None:
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j:
            self.parent[root_i] = root_j


class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        result = []
        uf = DisjointUnion(n)

        for u, v in requests:
            root_u = uf.find(u)
            root_v = uf.find(v)

            if root_u == root_v:
                # Already part of the same friend group
                result.append(True)
                continue

            can_connect = True
            for x, y in restrictions:
                root_x = uf.find(x)
                root_y = uf.find(y)

                # Check if u or v overlap friend groups with x and y
                if (
                    (root_u == root_x and root_v == root_y) or
                    (root_u == root_y and root_v == root_x)
                ):
                    can_connect = False
                    break

            if can_connect:
                result.append(True)
                uf.unite(u, v)
            else:
                result.append(False)

        return result
