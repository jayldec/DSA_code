# You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed. All houses at this place are arranged in a circle. That means the first house is the neighbor of the last one. Meanwhile, adjacent houses have a security system connected, and it will automatically contact the police if two adjacent houses were broken into on the same night.
#
# Given an integer array nums representing the amount of money of each house, return the maximum amount of money you can rob tonight without alerting the police.
#
# Example 1:
#
# Input: nums = [2,3,2]
# Output: 3
# Explanation: You cannot rob house 1 (money = 2) and then rob house 3 (money = 2), because they are adjacent houses.
# Example 2:
#
# Input: nums = [1,2,3,1]
# Output: 4
# Explanation: Rob house 1 (money = 1) and then rob house 3 (money = 3).
# Total amount you can rob = 1 + 3 = 4.
# Example 3:
#
# Input: nums = [1,2,3]
# Output: 3
#
# Constraints:
#
# 1 <= nums.length <= 100
# 0 <= nums[i] <= 1000

class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0
        if n == 1:
            return nums[0]

        def maxgain(roberylist):
            prev = 0
            curr = 0
            for i in roberylist:
                prev, curr = curr, max(curr, i + prev)
            return curr

        return max(maxgain(nums[1:]), maxgain(nums[:-1]))

# class Solution:
#     def rob(self, nums: list[int]) -> int:
#         if len(nums) == 1:
#             return nums[0]
#         def robCnt(houses):
#             prev, curr = 0, 0
#             for amount in houses:
#                 prev, curr = curr, max(curr, prev + amount)
#             return curr
#         return max(robCnt(nums[:-1]), robCnt(nums[1:]))

# class Solution:
#     def rob(self, nums: List[int]) -> int:
#         if len(nums)==1:
#             return nums[0]
#         pc,cc=0,0
#         for i in nums[1:]:
#             pc,cc=cc,max(cc,pc+i)
#         ef=cc
#         pc,cc=0,0
#         for i in nums[:-1]:
#             pc,cc=cc,max(cc,pc+i)
#         el=cc
#         return max(ef,el)

