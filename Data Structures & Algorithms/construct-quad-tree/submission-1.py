"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def dfs(r, c, n):
            if n == 1:
                return Node(grid[r][c], True)

            half = n//2

            topleft = dfs(r, c, half)
            topright = dfs(r, c + half, half)
            bottomleft = dfs(r + half, c, half)
            bottomright = dfs(r + half, c + half, half)

            if (topleft.isLeaf and topright.isLeaf and bottomleft.isLeaf and bottomright.isLeaf and topleft.val == topright.val == bottomleft.val == bottomright.val):
                return topleft

            return Node(0, False, topleft, topright, bottomleft, bottomright)
        return dfs(0, 0, len(grid))