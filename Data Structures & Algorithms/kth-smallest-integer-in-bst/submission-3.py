# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maximum(self, subtree: TreeNode, parent: TreeNode) -> TreeNode:
        while subtree.right and subtree.right != parent:
            subtree = subtree.right

        return subtree
        
    def predecessor(self, root: TreeNode) -> TreeNode:
        cur = root
        if cur.left:
            return self.maximum(cur.left, root)
        return root
        
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        cur = root
        while cur:
            if not cur.left:
                k -= 1
                if k == 0:
                    return cur.val
                cur = cur.right
            else:
                pred = self.predecessor(cur)
                if not pred.right:
                    pred.right = cur
                    cur = cur.left
                else:
                    pred.right = None
                    k -= 1
                    if k == 0:
                        return cur.val
                    cur = cur.right

        return -1