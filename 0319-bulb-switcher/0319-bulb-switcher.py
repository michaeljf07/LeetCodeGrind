class Solution:
    def bulbSwitch(self, n: int) -> int:
        """
        Example: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
        - Bulbs are initially off
        - After n rounds, for all natural numbers:
            - even number of unique factors => off
            - odd number of unique factors => on
        - Every number that is *not* a perfect square has an even number of factors
            - e.g. 2 = 2 * 1
                   6 = 2 * 3
        - Perfect squares have an odd number of factors because one factor is repeated => on after n rounds
            - e.g. 9 = 3 * 3
                   36 = 6 * 6
        
        If k is a natural number, then k^2 is a perfect square.

        We want to find the number of choices of k s.t. k^2 <= n:
        k^2 <= n
        k <= sqrt(n)
        => there are floor(sqrt(n)) perfect squares in [1, n]
        """

        return math.floor(math.sqrt(n))
