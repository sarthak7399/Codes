# https://leetcode.com/problems/bulb-switcher-ii/

# Example 3:
# Input: n = 3, presses = 1
# Output: 4
# Explanation: Status can be:
# - [off, off, off] by pressing button 1
# - [on, off, on] by pressing button 2
# - [off, on, off] by pressing button 3
# - [off, on, on] by pressing button 4

class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        # Store all unique bulb configurations
        states = set()

        # There are 4 possible button operations, represented using 4 bits
        for mask in range(16):
            # Count how many distinct buttons are pressed an odd number of times
            ones = bin(mask).count('1')

            # Skip combinations that require more presses than available
            # or cannot use all presses due to parity constraints
            if presses < ones or (presses - ones) % 2 != 0:
                continue

            # Initially, all bulbs are ON
            s = ['1'] * n

            # Calculate the effect of the selected button operations
            for i in range(n):
                flips = 0

                # Button 1: Flip all bulbs
                if mask & 1:
                    flips += 1

                # Button 2: Flip bulbs at even positions (1-based indexing)
                if (mask & 2) and (i % 2 == 1):
                    flips += 1

                # Button 3: Flip bulbs at odd positions (1-based indexing)
                if (mask & 4) and (i % 2 == 0):
                    flips += 1

                # Button 4: Flip bulbs at positions divisible by 3 (1-based indexing)
                if (mask & 8) and (i % 3 == 0):
                    flips += 1

                # A bulb changes state only if it is flipped an odd number of times
                if flips % 2:
                    s[i] = '0'

            # Add the resulting configuration (duplicates are ignored)
            states.add(''.join(s))

        # Return the number of distinct possible configurations
        return len(states)