# https://leetcode.com/problems/ugly-number-iii/

# Example 1:
# Input: n = 3, a = 2, b = 3, c = 5
# Output: 4
# Explanation: The ugly numbers are 2, 3, 4, 5, 6, 8, 9, 10... The 3rd is 4.

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        # Calculate GCD using the Euclidean algorithm
        def gcd(x, y):
            return x if y == 0 else gcd(y, x % y)

        # Calculate LCM using the formula: (x * y) // GCD(x, y)
        def lcm(x, y):
            return x // gcd(x, y) * y

        # Store the three given divisors
        A, B, C = a, b, c

        # Calculate LCMs of every pair of divisors
        ab = lcm(A, B)
        ac = lcm(A, C)
        bc = lcm(B, C)

        # Calculate LCM of all three divisors
        abc = lcm(ab, C)

        # Initialise binary search boundaries
        # The nth ugly number lies within this range
        lo, hi = 1, 2 * 10**9

        # Binary search to find the nth ugly number
        while lo < hi:
            mid = lo + (hi - lo) // 2

            # Count numbers <= mid that are divisible by
            # at least one of A, B or C using Inclusion-Exclusion
            cnt = (mid // A + mid // B + mid // C
                   - mid // ab - mid // ac - mid // bc
                   + mid // abc)

            # If at least n ugly numbers exist up to mid,
            # search in the lower half
            if cnt >= n:
                hi = mid
            else:
                # Otherwise, search in the upper half
                lo = mid + 1

        # Return the smallest number containing at least n ugly numbers
        return lo