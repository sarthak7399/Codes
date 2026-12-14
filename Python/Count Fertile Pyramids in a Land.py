# https://leetcode.com/problems/count-fertile-pyramids-in-a-land/

# Example 1:
# Input: grid = [[0,1,1,0],[1,1,1,1]]
# Output: 2
# Explanation: The 2 possible pyramidal plots are shown in blue and red respectively.
# There are no inverse pyramidal plots in this grid. 
# Hence total number of pyramidal and inverse pyramidal plots is 2 + 0 = 2.

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count(G: list[list[int]]) -> int:
            # ans stores the total number of pyramids
            # prv stores the pyramid heights from the previous row
            ans, prv = 0, [0] * len(G[0])

            # Process the grid row by row
            for row in G:
                # Start with the current row's values
                cur = row[:]

                # Check only middle columns, as pyramids need
                # cells on both the left and right sides
                for c in range(1, len(row) - 1):
                    if row[c]:
                        # The maximum pyramid height depends on the
                        # minimum height of the three cells above it
                        above = min(prv[c - 1], prv[c], prv[c + 1])

                        # Add the number of new pyramids ending at this cell
                        cur[c] += above
                        ans += above

                # Update the previous row's pyramid heights
                prv = cur

            return ans

        # Count upright pyramids and inverted pyramids
        # Reverse the grid to count inverted pyramids as upright ones
        return count(grid) + count(grid[::-1])