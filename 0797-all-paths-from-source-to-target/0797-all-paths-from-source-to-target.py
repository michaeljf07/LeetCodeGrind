class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        n = len(graph)
        res = []
        def dfs(i: int, cur_path: list[int]) -> None:
            if i == n - 1:
                res.append(cur_path)
                return
            
            for nghbr in graph[i]:
                dfs(nghbr, cur_path + [nghbr])

        dfs(0, [0])
        return res
