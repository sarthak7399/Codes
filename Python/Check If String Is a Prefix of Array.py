# https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/

# Example 1:
# Input: s = "iloveleetcode", words = ["i","love","leetcode","apples"]
# Output: true
# Explanation:
# s can be made by concatenating "i", "love", and "leetcode" together.

from typing import List

class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        # Tracks the current position in string s
        i = 0

        # Iterate through words in the given order
        for word in words:

            # If the current word cannot fit in the remaining part of s,
            # it cannot be a valid prefix
            if len(word) > len(s) - i:
                return False

            # Match each character of the current word with s
            for ch in word:
                if s[i] != ch:
                    # Characters do not match, so return False
                    return False

                # Move to the next position in s
                i += 1

            # All characters of s have been matched using
            # a prefix of the words list
            if i == len(s):
                return True

        # All words have been checked, but s is not fully matched
        return False