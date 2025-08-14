# Given an integer array nums, return an array answer such that answer[i] is equal to the product of all the elements of nums except nums[i].
#
# The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.
#
# You must write an algorithm that runs in O(n) time and without using the division operation.
#
# Example 1:
#
# Input: nums = [1,2,3,4]
# Output: [24,12,8,6]
# Example 2:
#
# Input: nums = [-1,1,0,-3,3]
# Output: [0,0,9,0,0]
#
# Constraints:
#
# 2 <= nums.length <= 105
# -30 <= nums[i] <= 30
# The input is generated such that answer[i] is guaranteed to fit in a 32-bit integer.

import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res=[]
        n=len(nums)
        for i in range(n):
            l=nums[:i]
            r=nums[i+1:n]
            res.append(math.prod(l)*math.prod(r))
        # print(res)
        return res

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res=[1]*len(nums)
        left=1
        right=1
        for i in range(len(nums)):
            res[i]=left
            left*=nums[i]
        for j in range(len(nums)-1,-1,-1):
            res[j]*=right
            right*=nums[j]
        return res