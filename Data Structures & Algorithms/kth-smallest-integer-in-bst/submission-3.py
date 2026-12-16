# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        res = None
        def in_order(node):
            nonlocal count, res
            
            if not node or res is not None:
                return

            in_order(node.left)

            count += 1
            if count == k:
                res = node.val
                return

            in_order(node.right)

        in_order(root)
        return res