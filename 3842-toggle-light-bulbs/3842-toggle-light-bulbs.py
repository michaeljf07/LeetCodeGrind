class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = [False] * 101
        for bulb in bulbs:
            on[bulb] = not on[bulb]
        
        res = []
        for i, is_on in enumerate(on):
            if is_on:
                res.append(i)
        
        return res
