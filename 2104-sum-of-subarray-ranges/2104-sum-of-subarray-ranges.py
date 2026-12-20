class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        # n = len(nums)
        # dp_max = [[0] * for _ in range(n)]
        # dp_min = [[0] * for _ in range(n)]

        # res = 0

        # for i in range(n):
        #     dp_max[i][i] = nums[i]
        #     dp_min[i][i] = nums[i]
        #     for j in range(i + 1, j):
        #         dp_max[i][j] = max(dp_max[i][j - 1], nums[j])
        #         dp_min[i][j] = max(dp_min[i][j - 1], nums[j])
        #         res += dp_max[i][j] - dp_min[i][j]

        # return res

        n = len(nums)
        total = 0

        for i in range(n):
            cur_max = nums[i]
            cur_min = nums[i]

            for j in range(i + 1, n):
                cur_max = max(cur_max, nums[j])
                cur_min = min(cur_min, nums[j])
                total += cur_max - cur_min

        return total