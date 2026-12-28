# 1071. Greatest Common Divisor of Strings (Easy)
# https://leetcode.com/problems/greatest-common-divisor-of-strings/
# Submitted: 2026-12-11 09:57:14 +05:30 | Accepted
# Time: O(1) (estimated) | Space: O(n) (estimated)
# Runtime: 0 ms | Memory: 19.2 MB

import math
class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if str1 + str2 != str2 + str1:
            return ''
        return str1[:math.gcd(len(str1), len(str2))]
