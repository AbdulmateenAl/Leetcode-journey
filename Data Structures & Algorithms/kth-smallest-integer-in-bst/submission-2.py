# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # To get the maximum node in a subtree
    def maximum(self, node: TreeNode, cur: TreeNode) -> TreeNode:
        while node.right and node.right != cur:
            node = node.right
        return node
    
    # To get the rightmost value in the left subtree
    def predecessor(self, node: TreeNode) -> TreeNode:
        if node.left:  
            return self.maximum(node.left, node)
    
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # Using Morris Traversal
        cur = root
        res = None
        while cur:
            if not cur.left:
                k -= 1
                if k == 0:
                    res = cur.val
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
                        res = cur.val
                    cur = cur.right
                
        return res
                    