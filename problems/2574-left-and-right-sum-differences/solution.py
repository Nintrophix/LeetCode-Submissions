# 2574. Left and Right Sum Differences (Easy)
# https://leetcode.com/problems/left-and-right-sum-differences/
# Submitted: 2026-12-12 19:54:46 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 147 ms | Memory: 19.4 MB

class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        ans = []
        for i in range(len(nums)):
            ans.append(abs(sum(nums[:i]) - sum(nums[i+1:])))
        return ans
