# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        if root is None:
            return True
        left = self.height(root.left) 
        right = self.height(root.right)
        # left += 1
        # right += 1
        if abs(left - right) > 1:
            return False
        return self.isBalanced(root.left) and self.isBalanced(root.right)

    def height(self,root: TreeNode | None)-> int:
        if root is None:
            return 0
        left = self.height(root.left)
        right = self.height(root.right)
        return max(left,right) + 1
        