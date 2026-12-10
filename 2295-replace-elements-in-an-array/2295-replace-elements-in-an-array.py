class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        new_to_idx = {} # (new_val) -> idx in nums
        for i, num in enumerate(nums):
            new_to_idx[num] = i

        for old, new in operations:
            nums_idx = new_to_idx[old]
            nums[nums_idx] = new
            del new_to_idx[old]
            new_to_idx[new] = nums_idx
        
        return nums