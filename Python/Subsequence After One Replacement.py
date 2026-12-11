# https://leetcode.com/problems/subsequence-after-one-replacement/

# Example 1:
# Input: s = "cat", t = "chat"
# Output: true
# Explanation:
# Replace s[1] from 'a' to 'h'. The resulting string is "cht".
# "cht" is a subsequence of "chat" because we can match 'c', 'h', and 't' in order.

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        # a and b track the positions in s for matching characters in t
        a = b = 0
        n = len(s)

        # Try to match each character of t with characters in s
        for c in t:

            # Match the current character at position a
            if c == s[a]:
                a += 1

            # Ensure a stays ahead of b
            a = max(a, b + 1)

            # Match the current character at position b
            if c == s[b]:
                b += 1

            # All characters of s have been matched
            if a == n:
                return True

        # Not all characters could be matched
        return False