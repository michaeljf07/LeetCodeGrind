class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        val_to_idx = {}
        for i, num in enumerate(nums):
            val_to_idx[num] = i
        
        for old, new in operations:
            idx = val_to_idx[old]
            del val_to_idx[old]
            val_to_idx[new] = idx
            nums[idx] = new
        
        return nums
        