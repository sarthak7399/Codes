# https://leetcode.com/problems/sum-of-subarray-ranges/

# Example 1:
# Input: nums = [1,2,3]
# Output: 4
# Explanation: The 6 subarrays of nums are the following:
# [1], range = largest - smallest = 1 - 1 = 0 
# [2], range = 2 - 2 = 0
# [3], range = 3 - 3 = 0
# [1,2], range = 2 - 1 = 1
# [2,3], range = 3 - 2 = 1
# [1,2,3], range = 3 - 1 = 2
# So the sum of all ranges is 0 + 0 + 0 + 1 + 1 + 2 = 4.

class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        # Get all unique values in sorted order
        vals = sorted(set(nums))

        # Total number of possible subarrays
        total_subarrays = n * (n + 1) // 2
        area = 0

        # Process each gap between consecutive unique values
        for k in range(len(vals) - 1):
            v = vals[k]
            width = vals[k + 1] - v

            # Count subarrays that do not contain elements
            # on both sides of the current value boundary
            non_straddling = 0
            run_len = 0

            # State 0: element <= v, State 1: element > v
            prev_state = 0 if nums[0] <= v else 1

            # Count consecutive elements belonging to the same state
            for x in nums:
                state = 0 if x <= v else 1

                if state == prev_state:
                    # Extend the current consecutive run
                    run_len += 1
                else:
                    # Add all subarrays contained within the previous run
                    non_straddling += run_len * (run_len + 1) // 2

                    # Start a new run with the current element
                    run_len = 1
                    prev_state = state

            # Add subarrays contained within the final run
            non_straddling += run_len * (run_len + 1) // 2

            # Subarrays not counted above contain elements on both sides
            # of the boundary, so their range includes this gap
            area += (total_subarrays - non_straddling) * width

        # Return the sum of (maximum - minimum) over all subarrays
        return area