# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.max_diameter = 0
        self.diam(root)
        return self.max_diameter

    def diam(self, root: Optional[TreeNode]) -> int:

        if not root:
            return 0

        left_diam = self.diam(root.left)
        right_diam = self.diam(root.right)
        self.max_diameter = max(self.max_diameter, left_diam + right_diam)
        return max(left_diam, right_diam) + 1
        

        