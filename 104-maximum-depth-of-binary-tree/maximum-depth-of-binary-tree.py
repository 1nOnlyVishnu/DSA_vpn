# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
# class Solution:
#     def maxDepth(self, root: TreeNode | None) -> int:
#         if root is None:
#             return 0
#         queue = deque([(root,1)])
#         maxDepth = 0
#         while queue:
#             node, depth = queue.popleft()
#             maxDepth = max(depth, maxDepth)
#             if node.left is not None:
#                 queue.append((node.left,depth + 1))
#             if node.right is not None:
#                 queue.append((node.right, depth + 1))
#         return maxDepth
        
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        maxDepth = 1
        stack = [ (root, 1)]
        while stack:
            node, depth = stack.pop()
            if depth > maxDepth:
                maxDepth = depth
            if node.left is not None:
                stack.append((node.left ,depth + 1))
            if node.right is not None:
                stack.append((node.right ,depth + 1))
        return maxDepth