# Problem statement
# There is an integer array ‘A’ of size ‘N’.
#
# A sequence is successive when the adjacent elements of the sequence have a difference of 1.
#
# You must return the length of the longest successive sequence.
#
# Note:
#
# You can reorder the array to form a sequence.
# For example,
#
# Input:
# A = [5, 8, 3, 2, 1, 4], N = 6
# Output:
# 5
# Explanation:
# The resultant sequence can be 1, 2, 3, 4, 5.
# The length of the sequence is 5.

from typing import *

def longestSuccessiveElements(a : List[int]) -> int:
    num_set = set(a)  # Store elements in a HashSet
    longest = 0
    print(num_set)
    for num in num_set:
        # Start counting only if num is the beginning of a sequence
        if num - 1 not in num_set:
            length = 1
            while num + 1 in num_set:
                num += 1
                length += 1
            longest = max(longest, length)

    return longest



def long(a):
    ns=set(a)
    long=0
    for n in ns:
        if n-1 not in ns:
            length=1
            while n+1 in ns:
                length+=1
                n+=1
            long=max(long,length)
    return long

r=long([5, 8, 3, 2, 1, 4])
print(r)
