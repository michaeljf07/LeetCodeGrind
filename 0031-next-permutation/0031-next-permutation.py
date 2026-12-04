class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        if len(nums) <= 1:
            return nums

        n = len(nums)
        for i in range(n - 1, 0, -1):
            if nums[i] > nums[i - 1]:
                # we know there exists at least one number in nums[i:]
                # s.t. it is larger than nums[i - 1] so we swap nums[i - 1]
                # with the smallest number larger than nums[i - 1] to get the
                # next (smallest) permutation
                j = n - 1
                while nums[j] <= nums[i - 1]:
                    j -= 1
                nums[j], nums[i - 1] = nums[i - 1], nums[j]

                # we now want nums[i:] to be as small as possible (i.e. ascending order)
                # we know that nums[i:] is in descending order
                left, right = i, n - 1
                while left < right:
                    nums[left], nums[right] = nums[right], nums[left]
                    left += 1
                    right -= 1
                return

        nums.reverse()
        