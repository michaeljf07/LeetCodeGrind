class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        sum_ranges = 0
        n = len(nums)

        # dp_max[i][j] = the largest element in subarray nums[i:j+1]
        dp_max = [[0] * n for _ in range(n)]
        # dp_min[i][j] = the smallest element in subarray nums[i:j+1]
        dp_min = [[0] * n for _ in range(n)]

        for i in range(n):
            # Base cases
            dp_max[i][i] = nums[i]
            dp_min[i][i] = nums[i]
            for j in range(i + 1, n):
                dp_max[i][j] = max(dp_max[i][j - 1], nums[j])
                dp_min[i][j] = min(dp_min[i][j - 1], nums[j])
                sum_ranges += dp_max[i][j] - dp_min[i][j]

        return sum_ranges
