# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        q = deque([(root, float("-inf"), float("inf"))])

        while q:
            cur, lowerbound, upperbound = q.popleft()
            if not cur:
                continue

            if cur.left and (cur.left.val <= lowerbound or cur.left.val >= cur.val):
                return False
            if cur.right and (cur.right.val <= cur.val or cur.right.val >= upperbound):
                return False

            q.append((cur.left, lowerbound, cur.val))
            q.append((cur.right, cur.val, upperbound))
            
        return True