class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        # diff[i] = the difference in number of bulbs covering index i compared to i - 1
        diff = [0] * (n + 1)

        for i, light in enumerate(lights):
            if light == 0:
                continue
            left = max(0, i - light)
            right = min(n - 1, i + light)
            diff[left] += 1
            diff[right + 1] -= 1

        added = 0
        active = 0  # number of bulbs covering the current index
        covered_until = -1  # Farthest index covered by added bulbs

        for i in range(n):
            active += diff[i]
            if active == 0 and i > covered_until:
                added += 1
                covered_until = i + 2  # Place bulb at i + 1 -> covers [i, i + 2]

        return added
