class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        Sliding Window
        1. Create a left pointer and iterate over s with a right pointer
        2. Keep a count hashmap that stores the frequency of each character in the window
        3. window length - most times a single character appears = number of replacements needed
        4. if replacements needed is more than k, we have to shrink the window
        """

        window_counts = {}
        left = 0
        max_freq_of_any_char = 0
        longest = 0

        for right in range(len(s)):
            char_entering = s[right]
            
            # Add the char entering the window
            window_counts[char_entering] = 1 + window_counts.get(char_entering, 0)
            max_freq_of_any_char = max(max_freq_of_any_char, window_counts[char_entering])

            window_length = right - left + 1
            replacements_needed = window_length - max_freq_of_any_char
            # Shrink the window from the left
            if replacements_needed > k:
                char_exiting = s[left]
                window_counts[char_exiting] -= 1
                left += 1

            longest = max(longest, right - left + 1)


        return longest