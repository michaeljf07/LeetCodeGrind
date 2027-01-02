class Solution:
    def secondHighest(self, s: str) -> int:
        first_largest = second_largest = float("-infinity")

        for char in s:
            is_digit = 48 <= ord(char) and ord(char) <= 57
            if is_digit:
                int_char = int(char)
                if int_char > first_largest:
                    second_largest = first_largest
                    first_largest = int_char
                elif int_char != first_largest and int_char > second_largest:
                    second_largest = int_char

        return second_largest if second_largest != float("-infinity") else -1
