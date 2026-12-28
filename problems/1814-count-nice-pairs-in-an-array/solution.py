# 1814. Count Nice Pairs in an Array (Medium)
# https://leetcode.com/problems/count-nice-pairs-in-an-array/
# Submitted: 2026-12-11 13:42:18 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 157 ms | Memory: 28.2 MB

class Solution:
    def countNicePairs(self, nums: list[int]) -> int:
        res = 0
        count = collections.Counter()
        for a in nums:
            b = int(str(a)[::-1])
            res += count[a - b]
            count[a - b] += 1
        return res % (10**9 + 7)
