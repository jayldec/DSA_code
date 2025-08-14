# class Solution:
#     def maxProduct(self, nums: List[int]) -> int:
#         if len(nums)==1:
#             return nums[0]
#         maxproduct=0
#         cur_prod=1
#         for i in nums:
#             # if cur_prod<=0:
#             #     cur_prod=1
#             cur_prod*=i
#             print(cur_prod)
#             maxproduct=max(maxproduct,cur_prod)
#             print(maxproduct)
#         print(maxproduct)
#         return maxproduct

# class Solution:
#     def maxProduct(self, nums: List[int]) -> int:
#         max_product = nums[0]
#         min_product = nums[0]
#         global_max = nums[0]

#         for i in range(1, len(nums)):
#             current = nums[i]

#             temp_max = max(current, current * max_product, current * min_product)
#             min_product = min(current, current * max_product, current * min_product)

#             max_product = temp_max
#             global_max = max(global_max, max_product)

#         return global_max


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        prefix = 1
        suffix = 1
        n = len(nums)
        ans = -float('inf')
        for i in range(len(nums)):
            if prefix == 0:
                prefix = 1
            if suffix == 0:
                suffix = 1
            prefix = prefix * nums[i]
            suffix = suffix * nums[n - i - 1]
            ans = max(prefix, ans, suffix)
        return ans

    # def maxProduct(self, nums: List[int]) -> int:
    #     ans = float("-inf")
    #     maxmul = 1
    #     minmul = 1
    #     for i in range(len(nums)):
    #         if maxmul == 0:
    #             maxmul = 1
    #         if minmul == 0:
    #             minmul = 1
    #         minmul = minmul * nums[i]
    #         maxmul = maxmul * nums[len(nums) - i - 1]
    #         ans = max(minmul, ans, maxmul)
    #     return ans


