class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack: list[tuple[int, int]] = [] # (temp, idx)

        for i, temp in enumerate(temperatures):
            # Pop from the stack as long as the current temp is greater
            # than the previous one
            while len(stack) > 0 and stack[-1][0] < temp:
                stack_temp, stack_idx = stack.pop()
                res[stack_idx] = i - stack_idx

            stack.append((temperatures[i], i))

        return res