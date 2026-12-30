class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        cur = best = nums[0]

        for num in nums[1:]:
            # cur = cur + num => extend subarray
            # cur = num => start new subarray from num because num is larger than the previous subarray sum
            cur = max(num, cur + num)
            best = max(best, cur)

        return best