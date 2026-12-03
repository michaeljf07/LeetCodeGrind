import random
from collections import defaultdict


class Solution:

    def __init__(self, nums: list[int]):
        self.indices = defaultdict(list)
        for i in range(len(nums)):
            self.indices[nums[i]].append(i)

    def pick(self, target: int) -> int:
        indices = self.indices[target]
        return random.choice(indices)



# Your Solution object will be instantiated and called as such:
# obj = Solution(nums)
# param_1 = obj.pick(target)