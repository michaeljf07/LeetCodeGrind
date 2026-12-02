from collections import defaultdict


class UnionFind:
    def __init__(self, n: int):
        self.parents = list(range(n))
        # size[i] = number of nodes in the ith parent's tree
        self.size = [1] * n

    def find(self, x: int) -> int:
        while x != self.parents[x]:
            self.parents[x] = self.parents[self.parents[x]]
            x = self.parents[x]
        return x
    
    def unite(self, a: int, b: int) -> None:
        root_a = self.find(a)
        root_b = self.find(b)
        if root_a != root_b:
            # attach smaller tree under larger tree
            if self.size[root_a] < self.size[root_b]:
                root_a, root_b = root_b, root_a
            self.parents[root_b] = root_a
            self.size[root_a] += self.size[root_b]


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        uf = UnionFind(len(s))

        # Ranges of pairs e.g. (0,1) and (1,2) can be grouped to
        # 0, 1, 2 because infinite swaps are allowed
        for a, b in pairs:
            uf.unite(a, b)
        
        groups = defaultdict(list)
        for i, char in enumerate(s):
            groups[uf.find(i)].append(char)
        
        # sort each groups[i] in descending order so we can pop
        # the smallest char from the end
        for chars in groups.values():
            chars.sort(reverse=True)
        
        return "".join(groups[uf.find(i)].pop() for i in range(n))
