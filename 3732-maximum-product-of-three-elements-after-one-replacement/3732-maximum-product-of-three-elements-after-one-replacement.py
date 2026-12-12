class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_product = 1

        replace_val = 10**5
        nums.sort(key=lambda x: abs(x))

        n = len(nums)
        for i in range(n - 2, n):
            if nums[i] == 0:
                return 0
            max_product *= nums[i]

        max_product *= replace_val if max_product >= 0 else -replace_val

        return max_product
