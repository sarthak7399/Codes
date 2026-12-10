# https://leetcode.com/problems/replace-elements-in-an-array/

# Example 1:
# Input: nums = [1,2,4,6], operations = [[1,3],[4,7],[6,1]]
# Output: [3,2,7,1]
# Explanation: We perform the following operations on nums:
# - Replace the number 1 with 3. nums becomes [3,2,4,6].
# - Replace the number 4 with 7. nums becomes [3,2,7,6].
# - Replace the number 6 with 1. nums becomes [3,2,7,1].
# We return the final array [3,2,7,1].

from typing import List

class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        # pos[v] stores the current index of value v in the array
        pos = [0] * 1_000_001

        # Build the initial mapping of values to their indices
        for i, v in enumerate(nums):
            pos[v] = i

        # Process each replacement operation
        for old, new in operations:

            # Find the current index of the value to be replaced
            i = pos[old]

            # Replace the old value with the new value in the array
            nums[i] = new

            # Update the index mapping for the new value
            pos[new] = i

        # Return the modified array
        return nums