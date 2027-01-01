class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        unique_combs = []
        candidates.sort()

        def backtrack(candidates_idx: int, path: list[int], cur_sum: int) -> None:
            if cur_sum == target:
                unique_combs.append(path.copy())
                return
            
            if target - cur_sum < candidates[candidates_idx]:
                return

            for i in range(candidates_idx, len(candidates)):
                path.append(candidates[i])
                backtrack(i, path, cur_sum + candidates[i])
                path.pop()
        
        backtrack(0, [], 0)
        return unique_combs
