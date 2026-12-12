# https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/

# Example 1:
# Input: nums = [-5,7,0]
# Output: 3500000
# Explanation:
# Replacing 0 with -105 gives the array [-5, 7, -105], which has a product (-5) * 7 * (-105) = 3500000. The maximum product is 3500000.

from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Track the two largest absolute values
        first = 0
        second = 0

        for num in nums:
            # Use absolute value since negative numbers can also give
            # a large product
            value = abs(num)

            # Update the two largest values if the current value is larger
            if value > first:
                second = first
                first = value
            elif value > second:
                # Update the second-largest value
                second = value

        # Return the product of the two largest absolute values,
        # multiplied by 100000 as required
        return first * second * 100000