class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        freq = {}
        for ch in nums:
            freq[ch] = freq.get(ch,0) + 1
            if freq[ch] > 1:
                return True
        return False