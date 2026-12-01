# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        # find middle of the linkedList using slow and fast
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second = slow.next
        slow.next = None
        # reverse second half using prev , current and nxt technique.
        prev = None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
        
        # merge two lists.
        first = head
        second = prev
        while second is not None:
            temp1 = first.next
            temp2 = second.next
            first.next = second
            second.next = temp1
            first , second = temp1, temp2

