# https://leetcode.com/problems/minimum-average-difference/

# Example 1:
# Input: nums = [2,5,3,9,5,3]
# Output: 3
# Explanation:
# - The average difference of index 0 is: |2 / 1 - (5 + 3 + 9 + 5 + 3) / 5| = |2 / 1 - 25 / 5| = |2 - 5| = 3.
# - The average difference of index 1 is: |(2 + 5) / 2 - (3 + 9 + 5 + 3) / 4| = |7 / 2 - 20 / 4| = |3 - 5| = 2.
# - The average difference of index 2 is: |(2 + 5 + 3) / 3 - (9 + 5 + 3) / 3| = |10 / 3 - 17 / 3| = |3 - 5| = 2.
# - The average difference of index 3 is: |(2 + 5 + 3 + 9) / 4 - (5 + 3) / 2| = |19 / 4 - 8 / 2| = |4 - 4| = 0.
# - The average difference of index 4 is: |(2 + 5 + 3 + 9 + 5) / 5 - 3 / 1| = |24 / 5 - 3 / 1| = |4 - 3| = 1.
# - The average difference of index 5 is: |(2 + 5 + 3 + 9 + 5 + 3) / 6 - 0| = |27 / 6 - 0| = |4 - 0| = 4.
# The average difference of index 3 is the minimum average difference so return 3.

from math import inf

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        # Store the array length and total sum of all elements
        n, total = len(nums), sum(nums)

        # left stores the prefix sum
        # best tracks the minimum average difference found so far
        # ans stores the index where the minimum difference occurs
        left, best, ans = 0, inf, 0

        # Iterate through the array and consider each index as a split point
        for i, x in enumerate(nums):

            # Update the sum of the left subarray
            left += x

            # Calculate the absolute difference between:
            # 1. Average of elements from index 0 to i
            # 2. Average of elements from index i+1 to n-1
            #
            # max(n - i - 1, 1) handles the case when the right subarray is empty.
            # In that case, (total - left) // 1 evaluates to 0.
            diff = abs(
                left // (i + 1) -
                (total - left) // max(n - i - 1, 1)
            )

            # Update the minimum difference and its corresponding index
            if diff < best:
                best, ans = diff, i

        # Return the index having the minimum average difference
        return ans