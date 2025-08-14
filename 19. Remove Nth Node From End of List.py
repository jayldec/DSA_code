# Given the head of a linked list, remove the nth node from the end of the list and return its head.
# Example 1:
#
#
# Input: head = [1,2,3,4,5], n = 2
# Output: [1,2,3,5]
# Example 2:
#
# Input: head = [1], n = 1
# Output: []
# Example 3:
#
# Input: head = [1,2], n = 1
# Output: [1]
#
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# class Solution:
#     def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: ListNode, n: int) -> ListNode:
        dummy = ListNode(-1)  # Dummy node to handle edge cases
        dummy.next = head
        fast = slow = dummy  # Both pointers start at dummy

        # Move `fast` pointer n+1 steps ahead
        for _ in range(n + 1):
            if fast:
                fast = fast.next

        # Move `fast` to the end while moving `slow`
        while fast:
            slow = slow.next
            fast = fast.next

        # Remove `n`th node by skipping it
        slow.next = slow.next.next

        return dummy.next  # Return the modified list

