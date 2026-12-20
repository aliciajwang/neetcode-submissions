# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        if not root:
            return None

        if root.val == p.val or root.val == q.val:
            return root

        if self.inTree(root.left, p) and self.inTree(root.right, q):
            return root
        if self.inTree(root.right, p) and self.inTree(root.left, q):
            return root

        return self.lowestCommonAncestor(root.left, p, q) or self.lowestCommonAncestor(root.right,p , q)
    def inTree(self, root, v):

        if not root:
            return False
        if root.val == v.val:
            return True

        return self.inTree(root.left, v) or self.inTree(root.right, v)