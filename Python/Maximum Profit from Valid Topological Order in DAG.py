# https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/

# Example 2:
# Input: n = 3, edges = [[0,1],[0,2]], score = [1,6,3]
# Output: 25
# Explanation:
# Nodes 1 and 2 depend on node 0, so the most optimal valid order is [0, 2, 1].
# Node	Processing Order	Score	Multiplier	Profit Calculation
# 0	1st	1	1	1 × 1 = 1
# 2	2nd	3	2	3 × 2 = 6
# 1	3rd	6	3	6 × 3 = 18
# The maximum total profit achievable over all valid topological orders is 1 + 6 + 18 = 25.

from typing import List

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # pre[i] stores the bitmask of all prerequisite nodes of node i
        pre = [0] * n

        for u, v in edges:
            # Node u must be processed before node v
            pre[v] |= (1 << u)

        # Total number of possible subsets of nodes
        N = 1 << n

        # dp[mask] stores the maximum profit for the selected set of nodes
        dp = [-1] * N

        # Initially, no nodes are selected and profit is zero
        dp[0] = 0

        # Iterate through all possible selected-node combinations
        for mask in range(N):
            # Skip unreachable states
            if dp[mask] < 0:
                continue

            # Current position is the number of selected nodes + 1
            pos = bin(mask).count("1") + 1

            # Try selecting each node that has not been processed yet
            for i in range(n):
                if mask & (1 << i):
                    continue

                # Check whether all prerequisites of node i are already selected
                if (pre[i] & mask) != pre[i]:
                    continue

                # Create a new mask by selecting node i
                nmask = mask | (1 << i)

                # Update the maximum profit by placing node i at position pos
                dp[nmask] = max(dp[nmask], dp[mask] + score[i] * pos)

        # Return the maximum profit after processing all nodes
        return dp[N - 1]