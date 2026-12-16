# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True 
        
        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)

        return abs(right - left) <=1 and self.isBalanced(root.right) and self.isBalanced(root.left) 



    def maxDepth(self, root):
        if not root:
            return 0 

        if not root.left and not root.right:
            return 1 

        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))