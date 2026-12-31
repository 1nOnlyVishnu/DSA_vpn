# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        if root is None:
            return False
        stack = [ (root, root.val) ]
        while stack:
            node, currentSum = stack.pop()
            if node.left is None and node.right is None and currentSum == targetSum:
                return True
            if node.left is not None:
                stack.append((node.left, node.left.val + currentSum))
            if node.right is not None:
                stack.append((node.right, node.right.val + currentSum))
            
        return False
