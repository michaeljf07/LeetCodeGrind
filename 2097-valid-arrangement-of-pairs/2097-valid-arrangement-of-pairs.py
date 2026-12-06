from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        # Every pair [start, end] can be represented by a directed edge in
        # a graph from node start to end.
        # We want to find a path through the graph s.t. we walk through
        # every edge exactly once.

        adj = defaultdict(list)
        in_out_deg = defaultdict(int)
        for start, end in pairs:
            adj[start].append(end)
            in_out_deg[start] += 1  # leaving a node
            in_out_deg[end] -= 1  # arriving at a node

        # There are two possiblities:
        # 1. One node has out - in == 1 (the start node, since we leave it
        # one more time than we enter it) and one node has out - in == -1
        # (the end node). All other nodes have 0.
        # 2. All nodes have out - in == 0 (any node can be the start)
        start_node = pairs[0][0]
        for node in in_out_deg:
            if in_out_deg[node] == 1:
                start_node = node
                break

        path = []
        def dfs(curr: int):
            while adj[curr]:
                next_node = adj[curr].pop()
                dfs(next_node)
                path.append([curr, next_node])

        dfs(start_node)
        return path[::-1]
