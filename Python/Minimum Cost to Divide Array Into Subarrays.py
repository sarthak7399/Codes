# https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/

# Example 1:
# Input: nums = [3,1,4], cost = [4,6,6], k = 1
# Output: 110
# Explanation:
# The minimum total cost possible can be achieved by dividing nums into subarrays [3, 1] and [4].
# The cost of the first subarray [3,1] is (3 + 1 + 1 * 1) * (4 + 6) = 50.
# The cost of the second subarray [4] is (3 + 1 + 4 + 1 * 2) * 6 = 60.

from itertools import accumulate
from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        # N[i] stores the prefix sum of nums up to index i - 1
        N = [0, *accumulate(nums)]

        # S[i] stores the suffix sum of cost starting from index i
        S = [*accumulate(cost[::-1])][::-1]

        # dp[j] stores the minimum cost to process the first j elements
        dp = [0] * (n + 1)

        # Calculate the minimum cost for every prefix of nums
        for j in range(1, n + 1):

            # Try every possible starting index i of the last segment
            # Cost of the segment = (sum of nums[i:j] + k) * sum of cost[i:]
            # Add the minimum cost required to process the previous elements
            dp[j] = min(
                dp[i] + (N[j] - N[i] + k) * S[i]
                for i in range(j)
            )

        # Return the minimum cost to process the entire array
        return dp[n]