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