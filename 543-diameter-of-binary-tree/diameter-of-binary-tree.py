# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0
        self.solve(root)
        return self.res

    def solve(self, root: Optional[TreeNode])-> int:
        if root is None:
            return 0
        left = self.solve(root.left)
        right = self.solve(root.right)

        self.res = max(self.res, left + right)
        return max(left,right) + 1
        