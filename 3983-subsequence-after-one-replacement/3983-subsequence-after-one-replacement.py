class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if len(s) > len(t):
            return False

        exact = 0 # longest prefix of s matched with no change
        fixed = 0 # longest prefix of s matched with at most one change

        for ch in t:
            # 1. Extend fixed with an exact match: fixed + (ch == s[fixed])
            # 2. Or spend our 1 allowed change to advance exact
            fixed = max(fixed + (ch == s[fixed]), exact + 1)
            exact += (ch == s[exact])

            if fixed == len(s):
                return True

        return False