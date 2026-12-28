class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        cur_max = 0
        cur_min = 0
        best = 0
        for x in nums:
            cur_max = max(cur_max + x, 0)
            cur_min = min(cur_min + x, 0)
            best = max(best, -cur_min, cur_max)
        return best