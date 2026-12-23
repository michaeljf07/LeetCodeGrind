class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        s_len = len(s)
        words_len = len(s)
        s_posn, words_posn = 0, 0

        while s_posn < s_len and words_posn < words_len:
            for char in words[words_posn]:
                if s_posn >= s_len or s[s_posn] != char:
                    return False
                s_posn += 1
            words_posn += 1

        return s_posn == s_len
