# 169. Majority Element (Easy)
# https://leetcode.com/problems/majority-element/
# Submitted: 2026-12-16 19:33:51 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 15 ms | Memory: 21.4 MB

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = defaultdict(int)
        n = len(nums)
        
        for num in nums:
            count[num] += 1
        
        n = n//2
        for key, value in count.items():
            if value > n:
                return key
        return 0
