# You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).
#
# Find two lines that together with the x-axis form a container, such that the container contains the most water.
#
# Return the maximum amount of water a container can store.
#
# Notice that you may not slant the container.
#
# Example 1:
#
# Input: height = [1,8,6,2,5,4,8,3,7]
# Output: 49
# Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. In this case, the max area of water (blue section) the container can contain is 49.
# Example 2:
#
# Input: height = [1,1]
# Output: 1

class Solution:
    def maxArea(self, height: List[int]) -> int:
        i = 0
        res = []
        j = len(height) - 1
        while i < j:
            mintemp = min(height[i], height[j])
            maxwater = mintemp * (j - i)
            # print(maxwater)
            res.append(maxwater)
            # res=max(maxwater,res)
            if height[i] < height[j]:
                i += 1
            else:
                j -= 1
        # print(max(res))
        return max(res)
# class Solution:
#     def maxArea(self, height):
#         left = 0            # Left pointer starting from the leftmost edge
#         right = len(height) - 1  # Right pointer starting from the rightmost edge
#         maxWater = 0        # Initialize the maximum water capacity

#         while left < right:
#             # Calculate the width of the container
#             width = right - left

#             # Calculate the height of the container (the minimum height between the two lines)
#             h = min(height[left], height[right])

#             # Calculate the water capacity of the current container
#             water = width * h

#             # Update the maximum water capacity if the current container holds more water
#             maxWater = max(maxWater, water)

#             # Move the pointers towards each other
#             if height[left] < height[right]:
#                 left += 1
#             else:
#                 right -= 1

#         return maxWater


class Solution:
    def maxArea(self, height: List[int]) -> int:
        maxwater = []
        i = 0
        j = len(height) - 1
        while i < j:
            res = min(height[i], height[j])
            water = res * (j - i)
            maxwater.append(water)
            if height[i] < height[j]:
                i += 1
            else:
                j -= 1
        return max(maxwater)



