class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        cur_max = nums[0]
        best_max= nums[0]
        for x in nums[1:]:
            cur_max = max(cur_max + x, x)
            best_max = max(best_max, cur_max)
        return best_max