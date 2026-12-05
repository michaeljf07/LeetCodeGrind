class Solution:
    def resultingString(self, s: str) -> str:
        stack: list[str] = []
        for char in s:
            if stack:
                char_diff = abs(ord(stack[-1]) - ord(char))
                if char_diff == 1 or char_diff == 25:
                    stack.pop()
                    continue
            stack.append(char)

        return "".join(stack)
