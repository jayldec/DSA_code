# Given two strings s and t of lengths m and n respectively, return the minimum window substring of s such that every character in t (including duplicates) is included in the window. If there is no such substring, return the empty string "".
#
# The testcases will be generated such that the answer is unique.

from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""
        if len(s)<len(t):
            return ""

        t_dict=Counter(t)
        print(t_dict)
        min_st=''
        minlengths=0
        ls=[]
        for i in range(len(s)):
            for j in range(i,len(s)):
                # print(s[i:j+1])
                sdict=Counter(s[i:j+1])
                match=False
                for k,v in t_dict.items():
                    # print(v,sdict[k])
                    if v<=sdict[k]:
                        match=True
                    else:
                        match=False
                        break
                if match==True:
                    ls.append(s[i:j+1])
        return min(ls,key=len) if ls!=[] else ""


# chatgpt solution

from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""

        t_count = Counter(t)  # Frequency of characters in `t`
        window_count = {}  # Frequency of characters in the current window
        left = 0  # Left boundary of the window
        min_length = float("inf")  # Store minimum window length
        min_window = ""  # Store the minimum window substring
        required = len(t_count)  # Unique characters required
        formed = 0  # Unique characters met

        for right in range(len(s)):
            char = s[right]
            window_count[char] = window_count.get(char, 0) + 1

            if char in t_count and window_count[char] == t_count[char]:
                formed += 1  # A required character is fully met

            while formed == required:  # Valid window found
                # Update the minimum window if smaller
                if (right - left + 1) < min_length:
                    min_length = right - left + 1
                    min_window = s[left:right + 1]

                # Shrink the window from left
                window_count[s[left]] -= 1
                if s[left] in t_count and window_count[s[left]] < t_count[s[left]]:
                    formed -= 1  # A required character is no longer met
                left += 1  # Move left pointer forward

        return min_window
