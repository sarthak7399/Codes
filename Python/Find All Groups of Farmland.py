# https://leetcode.com/problems/find-all-groups-of-farmland/

# Example 1:
# Input: land = [[1,0,0],[0,1,1],[0,1,1]]
# Output: [[0,0,0,0],[1,1,2,2]]
# Explanation:
# The first group has a top left corner at land[0][0] and a bottom right corner at land[0][0].
# The second group has a top left corner at land[1][1] and a bottom right corner at land[2][2].

from typing import List
class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        rows, cols = len(land), len(land[0])
        farmlands = []

        # Traverse every cell in the grid
        for i in range(rows):
            for j in range(cols):
                # Check if (i, j) is the top-left corner of a new farmland
                # A farmland starts here if there is no land immediately above or left
                if land[i][j] == 1 and (i == 0 or land[i - 1][j] == 0) and (j == 0 or land[i][j - 1] == 0):
                    bottom_row = i
                    right_col = j

                    # Expand downwards to find the bottom boundary
                    while bottom_row + 1 < rows and land[bottom_row + 1][j] == 1:
                        bottom_row += 1

                    # Expand rightwards to find the right boundary
                    while right_col + 1 < cols and land[i][right_col + 1] == 1:
                        right_col += 1

                    # Store the top-left and bottom-right coordinates
                    farmlands.append([i, j, bottom_row, right_col])

        # Return the coordinates of all farmland groups
        return farmlands