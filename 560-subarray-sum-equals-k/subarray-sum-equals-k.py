class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        total, count, seen = 0, 0, {0:1}
        for x in nums:
            total += x
            count += seen.get(total-k,0)
            seen[total] = seen.get(total,0)+1
        return count