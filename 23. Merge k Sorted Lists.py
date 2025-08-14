# You are given an array of k linked-lists lists, each linked-list is sorted in ascending order.
#
# Merge all the linked-lists into one sorted linked-list and return it.
# Example 1:
#
# Input: lists = [[1,4,5],[1,3,4],[2,6]]
# Output: [1,1,2,3,4,4,5,6]
# Explanation: The linked-lists are:
# [
#   1->4->5,
#   1->3->4,
#   2->6
# ]
# merging them into one sorted list:
# 1->1->2->3->4->4->5->6
# Example 2:
#
# Input: lists = []
# Output: []
# Example 3:
#
# Input: lists = [[]]
# Output: []
#
# Constraints:
#
# k == lists.length
# 0 <= k <= 104
# 0 <= lists[i].length <= 500
# -104 <= lists[i][j] <= 104
# lists[i] is sorted in ascending order.
# The sum of lists[i].length will not exceed 104.

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:


import heapq


class Solution:
    def mergeKLists(self, lists: List[ListNode]) -> ListNode:
        dummy = ListNode(-1)  # Dummy node to simplify merging
        curr = dummy
        heap = []

        # Initialize the heap with the head of each list
        for i, l in enumerate(lists):
            if l:
                heapq.heappush(heap, (l.val, i, l))  # (value, index, node)

        while heap:
            val, i, node = heapq.heappop(heap)  # Get smallest node
            curr.next = node  # Attach to merged list
            curr = curr.next  # Move pointer

            if node.next:
                heapq.heappush(heap, (node.next.val, i, node.next))  # Push next node

        return dummy.next  # Return merged list