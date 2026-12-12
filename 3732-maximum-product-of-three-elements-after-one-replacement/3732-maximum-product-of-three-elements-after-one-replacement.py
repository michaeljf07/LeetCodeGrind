class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        replace_abs_val = 10**5

        first_largest, second_largest = 0, 0

        for num in nums:
            abs_num = abs(num)
            if abs_num > first_largest:
                # abs_num is now the first_largest, and we make the current first_largest
                # the second_largest (shift down)
                first_largest, second_largest = abs_num, first_largest
            elif abs_num > second_largest:
                second_largest = abs_num
        
        max_product = first_largest * second_largest
        max_product *= replace_abs_val if max_product >= 0 else -replace_abs_val

        return max_product
