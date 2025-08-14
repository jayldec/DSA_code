# Given an integer array nums, find the subarray with the largest sum, and return its sum.
#
# Example
# 1:
#
# Input: nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
# Output: 6
# Explanation: The subarray [4,-1,2,1] has the largest sum 6.
#
# Example 2:
#
# Input: nums = [1]
# Output: 1
# Explanation: The subarray [1] has the largest sum 1
#
# Example 3:
#
# Input: nums = [5,4,-1,7,8]
# Output: 23
# Explanation: The subarray [5,4,-1,7,8] has the largest sum 23
#
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxsum=nums[0]
        cur_sum=0
        for i in nums:
            if cur_sum<=0:
                cur_sum=0
            cur_sum=cur_sum+i
            maxsum=max(maxsum,cur_sum)
        print(maxsum)
        return maxsum

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        prefix=1
        suffix=1
        n= len(nums)
        ans=-float('inf')
        for i in range(len(nums)):
            if prefix==0:
                prefix=1
            if suffix==0:
                suffix=1
            prefix= prefix*nums[i]
            suffix= suffix*nums[n-i-1]
            ans= max(prefix,ans,suffix)
        return ans