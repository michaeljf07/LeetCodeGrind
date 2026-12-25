class Solution:
    def maximumBags(self, capacity: list[int], rocks: list[int], additionalRocks: int) -> int:
        remaining_space = []
        for i in range(len(rocks)):
            remaining = capacity[i] - rocks[i]
            remaining_space.append(remaining)

        remaining_space.sort()

        max_bags = 0
        for remaining in remaining_space:
            # Not enough rocks to fill this bag (or any larger bag after it)
            if remaining > additionalRocks:
                return max_bags

            additionalRocks -= remaining
            max_bags += 1

        return max_bags

