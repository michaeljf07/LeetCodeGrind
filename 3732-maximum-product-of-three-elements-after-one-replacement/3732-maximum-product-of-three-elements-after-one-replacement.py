class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        REPLACE_ABS_VAL = 10**5

        first_largest, second_largest = 0, 0
        for num in nums:
            abs_num = abs(num)
            if abs_num > abs(first_largest):
                second_largest = first_largest
                first_largest = num
            elif abs_num > abs(second_largest):
                second_largest = num
        
        max_product = first_largest * second_largest
        max_product *= REPLACE_ABS_VAL if max_product >= 0 else -REPLACE_ABS_VAL

        return max_product

