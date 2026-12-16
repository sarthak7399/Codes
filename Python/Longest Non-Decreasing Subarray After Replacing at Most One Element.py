# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/

# Example 1:
# Input: nums = [1,2,3,1,2]
# Output: 4
# Explanation:
# Replacing nums[3] = 1 with 3 gives the array [1, 2, 3, 3, 2].
# The longest non-decreasing subarray is [1, 2, 3, 3], which has a length of 4.

from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        # left[i]: Length of the non-decreasing subarray ending at index i
        # right[i]: Length of the non-decreasing subarray starting at index i
        left, right = [1] * n, [1] * n

        # Build the lengths of non-decreasing subarrays from left to right
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1

        # Build the lengths of non-decreasing subarrays from right to left
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Initially, consider extending the longest existing run by replacing
        # one of its neighbouring elements, without exceeding the array length
        ans = min(max(left) + 1, n)

        # Try replacing each middle element to merge the runs on both sides
        for i in range(1, n - 1):
            # If the elements on either side are in non-decreasing order,
            # nums[i] can be replaced to join both runs
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])

        # Return the maximum possible length after one replacement
        return ans