# Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct.
# Example 1:
#
# Input: nums = [1,2,3,1]
#
# Output: true
#
# Explanation:
#
# The element 1 occurs at the indices 0 and 3.
#
# Example 2:
#
# Input: nums = [1,2,3,4]
#
# Output: false
#
# Explanation:
#
# All elements are distinct.
#
# Example 3:
#
# Input: nums = [1,1,1,3,3,4,3,2,4,2]
#
# Output: true
#
# Constraints:
#
# 1 <= nums.length <= 105
# -109 <= nums[i] <= 109

from collections import defaultdict
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        d=defaultdict(int)
        for i in nums:
            d[i]+=1
        l=list(d.values())
        print([i for i in l if i>=2])
        return True if [i for i in l if i>=2] !=[] else False

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        return False if len(set(nums))==len(nums) else True