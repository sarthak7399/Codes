# https://leetcode.com/problems/kth-distinct-string-in-an-array/

# Example 1:
# Input: arr = ["d","b","c","b","c","a"], k = 2
# Output: "a"
# Explanation:
# The only distinct strings in arr are "d" and "a".
# "d" appears 1st, so it is the 1st distinct string.
# "a" appears 2nd, so it is the 2nd distinct string.
# Since k == 2, "a" is returned. 

from typing import Counter, List

class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        # Count the frequency of each string in the array
        counter = Counter(arr)

        # Traverse the array to maintain the original order
        for v in arr:
            # Consider only strings that appear exactly once
            if counter[v] == 1:
                # Decrease k for each distinct string found
                k -= 1

                # Return the string when the kth distinct element is reached
                if k == 0:
                    return v

        # Return an empty string if fewer than k distinct strings exist
        return ''