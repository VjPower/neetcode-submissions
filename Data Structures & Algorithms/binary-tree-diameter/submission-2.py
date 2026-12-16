# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter = 0
        self.maxDepth(root, self.diameter)

        return self.diameter
        

    
    def maxDepth(self, root, diameter):
        if not root:
            return 0 
        if not root.left and not root.right:
            return 1 

        left = self.maxDepth(root.left, self.diameter)
        right = self.maxDepth(root.right, self.diameter)

        self.diameter = max(self.diameter, left + right)

        return 1 + max(left, right)

