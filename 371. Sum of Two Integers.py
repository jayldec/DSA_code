# Given two integers a and b, return the sum of the two integers without using the operators + and -.
#
# Example
# 1:
#
# Input: a = 1, b = 2
# Output: 3
# Example
# 2:
#
# Input: a = 2, b = 3
# Output: 5


# class Solution:
#     def getSum(self, a: int, b: int) -> int:
#         return a+b
class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF  # 32 bit mask
        maxInt = 2 ** 31 - 1

        while b != 0:
            sum = (a ^ b) & mask  # contain to 32 bits
            carry = (a & b) & mask  # contain to 32 bits
            a = sum
            b = carry << 1

        return a if a <= maxInt else ~(a ^ mask)
