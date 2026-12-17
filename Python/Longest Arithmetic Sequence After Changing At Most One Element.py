# https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/

# Example 1:
# Input: nums = [9,7,5,10,1]
# Output: 5
# Explanation:
# Replace nums[3] = 10 with 3. The array becomes [9, 7, 5, 3, 1].
# Select the subarray [9, 7, 5, 3, 1], which is arithmetic because consecutive elements have a common difference of -2.

from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        # L[i]: Length of the longest arithmetic subarray ending at index i
        # R[i]: Length of the longest arithmetic subarray starting at index i
        L = [0] * n
        R = [0] * n

        # Initialise the first two elements
        L[0] = 1
        L[1] = 2

        # Build arithmetic subarray lengths from left to right
        for i in range(2, n):
            # Extend the previous arithmetic subarray if the common difference matches
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                L[i] = L[i - 1] + 1
            else:
                # Start a new arithmetic subarray of length 2
                L[i] = 2

        # Initialise the last two elements
        R[n - 1] = 1
        R[n - 2] = 2

        # Build arithmetic subarray lengths from right to left
        for i in range(n - 3, -1, -1):
            # Extend the next arithmetic subarray if the common difference matches
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                R[i] = R[i + 1] + 1
            else:
                # Start a new arithmetic subarray of length 2
                R[i] = 2

        ans = 0

        # Consider the longest arithmetic subarray without any modification
        for i in range(n):
            ans = max(ans, L[i])

        # Consider modifying the last element of a left arithmetic subarray
        for i in range(n - 1):
            ans = max(ans, L[i] + 1)

        # Consider modifying the first element of a right arithmetic subarray
        for i in range(1, n):
            ans = max(ans, R[i] + 1)

        # Try modifying each middle element to merge the arithmetic
        # subarrays on its left and right
        for i in range(1, n - 1):

            # The difference between the neighbouring elements must be even
            # so that an integer can be inserted between them
            if (nums[i + 1] - nums[i - 1]) % 2 != 0:
                continue

            # Calculate the common difference after modifying nums[i]
            d = (nums[i + 1] - nums[i - 1]) // 2

            # Check whether the left arithmetic subarray can be extended
            left = 1
            if L[i - 1] >= 2 and nums[i - 1] - nums[i - 2] == d:
                left = L[i - 1]

            # Check whether the right arithmetic subarray can be extended
            right = 1
            if R[i + 1] >= 2 and nums[i + 2] - nums[i + 1] == d:
                right = R[i + 1]

            # Combine the left part, modified element and right part
            ans = max(ans, left + 1 + right)

        # Return the maximum possible arithmetic subarray length
        return ans