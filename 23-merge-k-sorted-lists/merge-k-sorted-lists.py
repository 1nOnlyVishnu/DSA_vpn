# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq

class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        heap = []

        for i, head in enumerate(lists):
            if head:
                heapq.heappush(heap, (head.val, i, head))

        dummy = ListNode(-1)
        curr = dummy

        while heap:
            val, i, smallest_node = heapq.heappop(heap)

            curr.next = smallest_node
            curr = curr.next

            if smallest_node.next:
                heapq.heappush(
                    heap,
                    (smallest_node.next.val, i, smallest_node.next)
                )

        return dummy.next