# https://leetcode.com/problems/replace-all-digits-with-characters/

# Example 1:
# Input: s = "a1c1e1"
# Output: "abcdef"
# Explanation: The digits are replaced as follows:
# - s[1] -> shift('a',1) = 'b'
# - s[3] -> shift('c',1) = 'd'
# - s[5] -> shift('e',1) = 'f'

class Solution:
    def replaceDigits(self, s: str) -> str:
        l = ""
        val = 0

        # Iterate through each character in the string
        for i in s:
            if i.isalpha():
                # Append the alphabet and store its ASCII value
                l += i
                val = ord(i)
            else:
                # Shift the previous alphabet by the given numeric value
                l += str(chr(val + int(i)))

        # Return the modified string
        return l