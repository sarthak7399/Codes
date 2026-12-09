# https://leetcode.com/problems/match-substring-after-replacement/

# Example 1:
# Input: s = "fool3e7bar", sub = "leet", mappings = [["e","3"],["t","7"],["t","8"]]
# Output: true
# Explanation: Replace the first 'e' in sub with '3' and 't' in sub with '7'.
# Now sub = "l3e7" is a substring of s, so we return true.

from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # place[c] stores the positions where character c appears in sub
        # Each position is represented using a bitmask
        place = defaultdict(int)

        for j, c in enumerate(sub):
            place[c] |= 1 << j

        # Initially, each character is accepted only at its original positions
        # fits[ch] stores all positions where character ch is allowed
        fits = place.copy()

        # Update accepted positions based on the replacement mappings
        # If old can be replaced by new, new is also accepted
        # wherever old appears in sub
        for old, new in mappings:
            fits[new] |= place[old]

        # state represents the currently matched positions using bitmask
        # last represents the bit corresponding to the final position of sub
        state, last = 0, 1 << len(sub) - 1

        # Iterate through each character in the main string
        for ch in s:

            # Shift the previous matching state to extend the current match
            # Add 1 to allow a new match to start at the current character
            # AND with fits[ch] to keep only valid matching positions
            #
            # Bit j indicates that the last j + 1 characters of s
            # match the first j + 1 characters of sub
            state = (state << 1 | 1) & fits[ch]

            # If the final bit is set, the entire substring has matched
            if state & last:
                return True

        # Return False if no valid matching substring is found
        return False