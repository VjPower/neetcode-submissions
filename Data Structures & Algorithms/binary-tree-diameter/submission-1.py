# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        if not root:
            return 0 

        max_depth = self.maxDepth(root.left) + self.maxDepth(root.right)

        return max(max_depth, max(self.diameterOfBinaryTree(root.left),self.diameterOfBinaryTree(root.right)))
        

    
    def maxDepth(self, root):
        if not root:
            return 0 
        if not root.left and not root.right:
            return 1 
        if not root.right:
            return 1 + self.maxDepth(root.left)
        if not root.left:
            return 1 + self.maxDepth(root.right)

        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
