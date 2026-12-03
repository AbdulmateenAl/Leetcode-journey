# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = []
        res = []
        cur = root

        # We do an in-order traversal and store our result in res
        # (get our values in ascending order)
        while cur or stack:
            while cur:
                stack.append(cur)
                cur = cur.left

            node = stack.pop()
            res.append(node.val)
            cur = node.right

        return res[k - 1] # We return the value(1-indexed)