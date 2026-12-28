# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/

# Example 1:
# Input: lights = [0,0,0,0]
# Output: 2
# Explanation:
# One optimal placement is:
# Install an additional bulb at position 1, illuminating positions [0, 1, 2].
# Install an additional bulb at position 3, illuminating positions [2, 3].
# Therefore, the minimum number of additional bulbs required is 2.

class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)

        # Convert each light's coverage into interval boundaries.
        # Store the farthest reach at the leftmost position it can cover.
        for i, v in enumerate(lights):
            if v == 0:
                continue

            # Calculate the leftmost position covered by the current light
            j = max(0, i - v)

            # Store the right boundary of its coverage interval
            # Keep the maximum reach if multiple lights start at the same position
            lights[i], lights[j] = 0, max(lights[j], i + v + 1)

        # Greedily count the minimum lights required to cover the entire range
        prev = 0
        count = 0

        for i, v in enumerate(lights):
            # A new coverage interval extends beyond the previously covered range
            if v > prev:
                # Calculate the number of lights needed to cover the gap
                count += max(0, i - prev + 2) // 3

                # Update the farthest covered position
                prev = v

        # Cover any remaining positions beyond the last covered boundary
        return count + max(0, n - prev + 2) // 3