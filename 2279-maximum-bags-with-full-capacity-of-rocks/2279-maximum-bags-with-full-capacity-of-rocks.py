class Solution:
    def maximumBags(self, capacity: list[int], rocks: list[int], additionalRocks: int) -> int:
        """
        1. create a list of the remaining space in each of the bags
        2. sort the remaining space list in ascending order (smaller number means closer to being full)
            - Greedy => only put additional rocks in the bags that are closest to being full
        3. iterate over the sorted remaining list
        4. subtract the remaining space from additionalRocks
        5. if additionalRocks < 0, then return
        """

        remaining_space: list[int] = []
        for i in range(len(rocks)):
            remaining = capacity[i] - rocks[i]
            remaining_space.append(remaining)
        
        remaining_space.sort()

        full_bags = 0
        for remaining in remaining_space:
            if additionalRocks < remaining:
                return full_bags
            additionalRocks -= remaining
            full_bags += 1

        return full_bags
