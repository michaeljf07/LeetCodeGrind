class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        # diff[i] = the difference in number of bulbs illuminating index i compared
        # to i - 1
        diff = [0] * (n + 1)
        for i, light in enumerate(lights):
            if light == 0:
                continue

            left = max(0, i - light)
            right = min(n - 1, i + light)
            # the left edge of the range is illuminated compard to left - 1
            diff[left] += 1
            # right + 1 loses a bulb because it is outside the range
            diff[right + 1] -= 1

        added = 0
        # the number of bulbs currently illuminating the current index.
        # active == 0 => we must add a bulb
        active = 0
        illuminated_until = (
            -1
        )  # furthest index where it and everything before is illuminated

        for i in range(n):
            active += diff[i]
            if active == 0 and illuminated_until < i:
                added += 1
                illuminated_until = i + 2

        return added
