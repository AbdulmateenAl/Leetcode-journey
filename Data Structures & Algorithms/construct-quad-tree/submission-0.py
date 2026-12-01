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
    # Checks if the values in the region are all the same
    def hasSameValues(self, grid, row_start, col_start, n) -> bool:
        value = grid[row_start][col_start]
        
        for row in range(row_start, row_start + n):
            for col in range(col_start, col_start + n):
                if value != grid[row][col]:
                    return False
        return True
        
    def construct(self, grid: List[List[int]]) -> 'Node':
        n = len(grid)
        return self.recursiveCall(grid, 0, 0, n)

    def recursiveCall(self, grid, row_start, col_start, n) -> 'Node':
        if self.hasSameValues(grid, row_start, col_start, n):
            node = Node(grid[row_start][col_start], True)
            return node

        half = n//2
        
        # If the values aren't uniform in the region, we recursively go to each quadrant
        topleft = self.recursiveCall(grid, row_start, col_start, half)
        topright = self.recursiveCall(grid, row_start, col_start + half, half)
        bottomleft = self.recursiveCall(grid, row_start + half, col_start, half)
        bottomright = self.recursiveCall(grid, row_start + half, col_start + half, half)

        return Node(0, False, topleft, topright, bottomleft, bottomright)