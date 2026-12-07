# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reversePair(self,node: ListNode | None, times: int) -> None:
        curr = node
        prev = None
        while times > 0 and curr is not None:
            nextt = curr.next
            curr.next = prev
            prev = curr
            curr = nextt
            times -= 1
    
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        if head == None:
            return head
        # size is the number of nodes we wanna reverse, in this case its 2 ( a pair )
        size = k
        # left pointer at head
        left = head
        # final answer to return
        res = None
        # storing previous left , so that we can like it to the next reversed pair.
         # 1 -> 2 -> 3 -> 4
         # 2 -> 1 ->  4 -> 3
         # to connect node 1 (initially left) to node 4 , we need to store previous left. so prevLeft is born here.
        prevLeft = None
        # right pointer at head or None. i just init at None.
        right = None
        while True:
            right = left
            for _ in range(size - 1):
                if right is None:
                    break
                else:
                    right = right.next
            if right is not None:
                # store next Node ( nextLeft ) so that we wont loose our connection to later nodes.
                nextLeft = right.next
                self.reversePair(left,size)
                # left.next = nextLeft
                if prevLeft is not None:
                    prevLeft.next = right
                    # prevLeft = left
                if res == None:
                    res = right
                prevLeft = left
                left = nextLeft
            else:
                if prevLeft is not None:
                    prevLeft.next = left
                if res is None:
                    res = left
                break
        return res
        
