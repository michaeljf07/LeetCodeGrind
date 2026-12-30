class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        answer = []

        total_product = 1
        num_zeroes = 0
        for num in nums:
            if num == 0:
                num_zeroes += 1
            else:
                total_product *= num
        
        for num in nums:
            if num_zeroes > 1:
                return [0] * len(nums)

            if num_zeroes == 1 and num == 0:
                answer.append(total_product)
            elif num_zeroes == 1:
                answer.append(0)
            else:
                answer.append(total_product // num)

        return answer
