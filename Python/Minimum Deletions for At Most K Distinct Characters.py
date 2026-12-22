# https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/

# Example 1:
# Input: s = "abc", k = 2
# Output: 1
# Explanation:
# s has three distinct characters: 'a', 'b' and 'c', each with a frequency of 1.
# Since we can have at most k = 2 distinct characters, remove all occurrences of any one character from the string.
# For example, removing all occurrences of 'c' results in at most k distinct characters. Thus, the answer is 1.

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # Store the frequency of each lowercase English character
        freq = [0] * 26

        for c in s:
            freq[ord(c) - 97] += 1

        # Keep only frequencies of characters present in the string
        counts = [f for f in freq if f > 0]

        # Sort frequencies in ascending order
        counts.sort()

        # Calculate how many distinct characters must be removed
        d = len(counts) - k

        # No deletion is required if distinct characters are already <= k
        if d <= 0:
            return 0

        # Remove characters with the smallest frequencies to minimise deletions
        return sum(counts[:d])