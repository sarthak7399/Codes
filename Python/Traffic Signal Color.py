# https://leetcode.com/problems/traffic-signal-color/

# Example 1:
# Input: timer = 60
# Output: "Red"
# Explanation:
# Since timer = 60, and 30 < timer <= 90, the answer is "Red".

class Solution:
    def trafficSignal(self, timer: int) -> str:
        # Timer is 0: Green signal
        if timer == 0:
            return "Green"

        # Timer is 30: Orange signal
        if timer == 30:
            return "Orange"

        # Timer is between 31 and 90: Red signal
        if 30 < timer <= 90:
            return "Red"

        # Any other timer value is invalid
        return "Invalid"