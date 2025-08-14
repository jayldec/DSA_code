# You are given the heads of two sorted linked lists list1 and list2.
#
# Merge the two lists into one sorted list. The list should be made by splicing together the nodes of the first two lists.
#
# Return the head of the merged linked list.
#
# Example 1:
# Input: list1 = [1,2,4], list2 = [1,3,4]
# Output: [1,1,2,3,4,4]
#
# Example 2:
#
# Input: list1 = [], list2 = []
# Output: []
#
# Example 3:
#
# Input: list1 = [], list2 = [0]
# Output: [0]

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # print(list1,list2)
        cur = list1
        cur1 = list2
        dummy = ListNode(None)
        curr = dummy
        while cur and cur1:
            if cur.val < cur1.val:
                curr.next = cur
                cur = cur.next
            else:
                curr.next = cur1
                cur1 = cur1.next
            curr = curr.next
        curr.next = cur if cur else cur1

        return dummy.next

# class Solution:
#     def mergeTwoLists(self, list1: ListNode, list2: ListNode) -> ListNode:
#         dummy = ListNode(-1)  # Dummy node to simplify merging
#         curr = dummy  # Pointer to build the merged list

#         while list1 and list2:
#             if list1.val < list2.val:
#                 curr.next = list1
#                 list1 = list1.next
#             else:
#                 curr.next = list2
#                 list2 = list2.next
#             curr = curr.next  # Move forward

#         # Attach the remaining nodes (if any)
#         curr.next = list1 if list1 else list2

#         return dummy.next  # Return merged list starting from dummy's next




