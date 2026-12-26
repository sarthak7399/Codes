# https://leetcode.com/problems/toggle-light-bulbs/

# Example 1:
# Input: bulbs = [10,30,20,10]
# Output: [20,30]
# Explanation:
# The bulbs[0] = 10th light bulb is currently off. We switch it on.
# The bulbs[1] = 30th light bulb is currently off. We switch it on.
# The bulbs[2] = 20th light bulb is currently off. We switch it on.
# The bulbs[3] = 10th light bulb is currently on. We switch it off.
# In the end, the 20th and the 30th light bulbs are on.

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        # Count how many times each bulb is toggled
        cnt = [0] * 101

        for x in bulbs:
            cnt[x] += 1

        ans = []

        # A bulb remains ON only if it is toggled an odd number of times
        # Iterate in ascending order to keep the result sorted
        for i in range(1, 101):
            if cnt[i] & 1:
                ans.append(i)

        # Return the indices of bulbs that remain ON
        return ans