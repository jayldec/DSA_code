# Given an integer array nums, move all the even integers at the beginning of the array followed by all the odd integers.
#
# Return any array that satisfies this condition.
# Example 1:
#
# Input: nums = [3,1,2,4]
# Output: [2,4,3,1]
# Explanation: The outputs [4,2,3,1], [2,4,1,3], and [4,2,1,3] would also be accepted.
# Example 2:
#
# Input: nums = [0]
# Output: [0]

class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        # resodd=[]
        # reseven=[]
        # for val in nums:
        #     if val%2==0:
        #         reseven.append(val)
        #     else:
        #         resodd.append(val)
        # print(resodd)
        # print(reseven)
        # return reseven+resodd

        left = 0
        for right in range(len(nums)):
            if nums[right] % 2 == 0:
                nums[right], nums[left] = nums[left], nums[right]
                left += 1
        return nums
