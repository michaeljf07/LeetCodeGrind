class Solution:
    def trap(self, height: List[int]) -> int:
        trapped_water = 0
        
        left = 0
        right = len(height) - 1

        # The max heights from the left and right seen so far
        left_max = height[left]
        right_max = height[right]

        while left < right:
            # We close the window from the side with smaller max height
            # because the height of the container is limited by it
            if left_max <= right_max:
                left += 1
                left_max = max(left_max, height[left])
                trapped_water += left_max - height[left]
            else:
                right -= 1
                right_max = max(right_max, height[right])
                trapped_water += right_max - height[right]

        return trapped_water
