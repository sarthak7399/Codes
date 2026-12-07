# https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/

# Example 1:
# Input: hamsters = "H..H"
# Output: 2
# Explanation: We place two food buckets at indices 1 and 2.
# It can be shown that if we place only one food bucket, one of the hamsters will not be fed.

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        i = 0

        # Iterate through each position in the string
        while i < n:

            # Skip positions that do not contain a hamster
            if hamsters[i] != 'H':
                i += 1
                continue

            # If the right cell is empty, place a bucket there
            # to feed the current hamster and potentially the next one
            if i + 1 < n and hamsters[i + 1] == '.':
                buckets += 1

                # Skip the next cell since it already contains a bucket
                i += 2

            # Otherwise, check if there is an empty cell on the left
            elif i > 0 and hamsters[i - 1] == '.':
                # The existing bucket on the left can feed this hamster
                buckets += 1

            else:
                # No adjacent empty cell is available for a bucket
                # Hence, feeding all hamsters is impossible
                return -1

            # Move to the next position
            i += 1

        # Return the minimum number of buckets required
        return buckets