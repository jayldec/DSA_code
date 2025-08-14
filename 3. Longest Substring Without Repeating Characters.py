# Given a string s, find the length of the longest substring without duplicate characters.
#
# Example 1:
#
# Input: s = "abcabcbb"
# Output: 3
# Explanation: The answer is "abc", with the length of 3.
# Example 2:
#
# Input: s = "bbbbb"
# Output: 1
# Explanation: The
# answer is "b", with the length of 1.
#
# Example 3:
#
# Input: s = "pwwkew"
# Output: 3
# Explanation: The answer is "wke", with the length of 3.
# Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.



def lengthOfLongestSubstring(s:str):
    strmap = {}
    maxvalue = 0
    for i in range(len(s)):
        stringip = ''
        for j in range(i, len(s)):
            stringip += s[j]
            if len(stringip) == len(set(stringip)):
                maxvalue = max(maxvalue, len(stringip))
    return maxvalue

print(lengthOfLongestSubstring('abcabc'))

# most optimised

class Solution(object):
    def lengthOfLongestSubstring(self, s):
        seen={}
        maxvalue=0
        l=0
        for r in range(len(s)):
            char=s[r]
            if char in seen and seen[char]>=l:
                l=seen[char]+1
            else:
                maxvalue=max(maxvalue,r-l+1)
            seen[char]=r
        return maxvalue


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charset=set()
        max_len=0
        l=0
        for r in range(len(s)):
            while s[r] in charset:
                charset.remove(s[l])
                print(s[r],s[l])
                l+=1
            print(charset)
            charset.add(s[r])
            print(charset)
            max_len=max(max_len,r-l+1)
        return max_len

