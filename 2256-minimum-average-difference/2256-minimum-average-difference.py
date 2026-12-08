class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)

        left = 0
        best = float("inf")
        best_idx = 0

        for i, num in enumerate(nums):
            left += num
            left_avg = left // (i + 1)
            right_avg = (total - left) // max(1, (n - i - 1)) # nothing on the right
            abs_diff = abs(left_avg - right_avg)
            
            if abs_diff < best:
                best = abs_diff
                best_idx = i

        return best_idx
