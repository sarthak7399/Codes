# https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/

# Example 1:
# Input: s1 = "internationalization", s2 = "i18n"
# Output: true
# Explanation: It is possible that "internationalization" was the original string.
# - "internationalization" 
#   -> Split:       ["internationalization"]
#   -> Do not replace any element
#   -> Concatenate:  "internationalization", which is s1.
# - "internationalization"
#   -> Split:       ["i", "nternationalizatio", "n"]
#   -> Replace:     ["i", "18",                 "n"]
#   -> Concatenate:  "i18n", which is s2

import functools
from typing import Iterator

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        def parse_int(s: str, i: int) -> Iterator[tuple[int, int]]:
            # Parse consecutive digits starting at index i
            # Yield every possible number and the number of digits consumed
            n = 0
            j = i
            while j < len(s) and s[j].isdigit():
                n = n * 10 + int(s[j])
                j += 1
                yield n, j - i

        @functools.cache
        def dfs(i: int, j: int, skip: int) -> bool:
            # skip represents the difference in wildcard characters:
            # Positive: s1 has extra characters to match
            # Negative: s2 has extra characters to match

            # Both strings are completely processed
            if i == len(s1) and j == len(s2):
                return skip == 0

            # If s1 has digits, interpret them as wildcard lengths
            if i < len(s1) and s1[i].isdigit():
                # Try every possible number formed by consecutive digits
                return any(dfs(i + k, j, skip - n) for n, k in parse_int(s1, i))

            # If s2 has digits, interpret them as wildcard lengths
            elif j < len(s2) and s2[j].isdigit():
                # Add the wildcard length to the difference
                return any(dfs(i, j + k, skip + n) for n, k in parse_int(s2, j))

            # If there is no unmatched wildcard, compare actual characters
            elif skip == 0 and i < len(s1) and j < len(s2):
                return s1[i] == s2[j] and dfs(i + 1, j + 1, skip)

            # If s1 has extra wildcard characters, consume one character from s1
            elif skip > 0 and i < len(s1):
                return dfs(i + 1, j, skip - 1)

            # If s2 has extra wildcard characters, consume one character from s2
            elif skip < 0 and j < len(s2):
                return dfs(i, j + 1, skip + 1)

            # No valid matching path exists
            return False

        # Start matching both strings from the beginning with no length difference
        return dfs(0, 0, 0)