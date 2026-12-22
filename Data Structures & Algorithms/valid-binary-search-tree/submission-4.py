# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def help(x, lower, upper):
            if not x:
                return True

            if not lower < x.val < upper:
                return False

            return help(x.left, lower, x.val) and help(x.right, x.val, upper)

        return help(root, float('-inf'), float("inf"))