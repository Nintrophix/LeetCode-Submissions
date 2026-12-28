# 560. Subarray Sum Equals K (Medium)
# https://leetcode.com/problems/subarray-sum-equals-k/
# Submitted: 2026-12-14 13:19:35 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(1) (estimated)
# Runtime: 31 ms | Memory: 21.8 MB

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        total, count, seen = 0, 0, {0:1}
        for x in nums:
            total += x
            count += seen.get(total-k,0)
            seen[total] = seen.get(total,0)+1
        return count
