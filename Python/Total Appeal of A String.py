# https://leetcode.com/problems/total-appeal-of-a-string/

# Example 1:
# Input: s = "abbca"
# Output: 28
# Explanation: The following are the substrings of "abbca":
# - Substrings of length 1: "a", "b", "b", "c", "a" have an appeal of 1, 1, 1, 1, and 1 respectively. The sum is 5.
# - Substrings of length 2: "ab", "bb", "bc", "ca" have an appeal of 2, 1, 2, and 2 respectively. The sum is 7.
# - Substrings of length 3: "abb", "bbc", "bca" have an appeal of 2, 2, and 3 respectively. The sum is 7.
# - Substrings of length 4: "abbc", "bbca" have an appeal of 3 and 3 respectively. The sum is 6.
# - Substrings of length 5: "abbca" has an appeal of 3. The sum is 3.
# The total sum is 5 + 7 + 7 + 6 + 3 = 28.

class Solution:
    def appealSum(self, s: str) -> int:
        n, last, ans = len(s), {}, 0

        # Traverse each character and calculate its contribution
        for i, c in enumerate(s):

            # Number of substrings starting at positions after
            # the previous occurrence of c and ending at or after i
            starts = i - last.get(c, -1)

            # Number of possible ending positions from i to the end
            ends = n - i

            # Total contribution of character c to the appeal of all substrings
            ans += starts * ends

            # Update the last occurrence of the current character
            last[c] = i

        # Return the sum of appeals of all substrings
        return ans