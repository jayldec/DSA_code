# Given a string s, return the longest palindromic substring in s.
# Example 1:
#
# Input: s = "babad"
# Output: "bab"
# Explanation: "aba" is also a valid answer.
# Example 2:
#
# Input: s = "cbbd"
# Output: "bb"

# Constraints:
#
# 1 <= s.length <= 1000
# s consist of only digits and English letters.

class Solution:
    def longestPalindrome(self, s: str) -> str:
        substring=[]
        for i in range(len(s)):
            for j in range(i,len(s)):
                # print(s[i:j+1])
                sub=s[i:j+1]
                if sub==sub[::-1]:
                    # print(sub)
                    substring.append(s[i:j+1])
        # print(max(substring,key=len))
        return max(substring,key=len)