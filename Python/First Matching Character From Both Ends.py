# https://leetcode.com/problems/first-matching-character-from-both-ends/

# Example 1:
# Input: s = "abcacbd"
# Output: 1
# Explanation:
# At index i = 1, s[1] and s[5] are both 'b'.
# No smaller index satisfies the condition, so the answer is 1.

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        # Initialise two pointers at the beginning and end of the string
        left, right = 0, len(s) - 1

        # Compare characters while the pointers have not crossed
        while left <= right:

            # If both characters match, return the left index
            if s[left] == s[right]:
                return left

            # Move the left pointer forward and right pointer backward
            left += 1
            right -= 1

        # Return -1 if no matching pair of characters is found
        return -1