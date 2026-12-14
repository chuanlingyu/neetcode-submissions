# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0

        def depth(node):
            if not node:
                return 0

            left_size = depth(node.left)
            right_size = depth(node.right)

            nonlocal res
            res = max(res, left_size + right_size)

            return max(left_size, right_size) + 1

        depth(root)

        return res