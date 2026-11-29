"""
https://leetcode.com/problems/bitwise-and-of-numbers-range/
201. Bitwise AND of Numbers Range
Given two integers left and right that represent the range [left, right], return the bitwise AND of all numbers in this range, inclusive.
Example 1:
Input: left = 5, right = 7
Output: 4
Example 2:
Input: left = 0, right = 0
Output: 0
Example 3:
Input: left = 1, right = 2147483647
Output: 0
Constraints:
0 <= left <= right <= 231 - 1
"""

# Time - O(logn)
# Space - O(1)


class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        # Bit Manipulation
        # res = 0
        # for i in range(32):
        #     bit = (left >> i) & 1  # bit shift right
        #     if not bit:
        #         continue
        #     remain = left % (1 << (i + 1))  # bit shift left
        #     diff = (1 << (i + 1)) - remain
        #     if right - left < diff:
        #         res = res | (1 << i)  # bit shift left
        # return res

        i = 0
        while left != right:
            left = left >> 1  # bit shift right
            right = right >> 1  # bit shift right
            i += 1
        return left << i  # bit shift left


sol = Solution()
print(sol.rangeBitwiseAnd(left=5, right=7))
print(sol.rangeBitwiseAnd(left=0, right=0))
print(sol.rangeBitwiseAnd(left=1, right=2147483647))
