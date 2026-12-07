class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        HAMSTER, EMPTY = 'H', '.'
        n = len(hamsters)
        buckets = 0

        i = 0
        while i < n:
            if hamsters[i] != HAMSTER:
                i += 1
                continue

            if i + 1 < n and hamsters[i + 1] == EMPTY:
                buckets += 1
                i += 2 # a hamster at i + 2 is fed
            elif i > 0 and hamsters[i - 1] == EMPTY:
                buckets += 1
            else:
                return -1

            i += 1

        return buckets

