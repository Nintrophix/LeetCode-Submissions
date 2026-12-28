class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        return max(list(itertools.accumulate(gain, initial = 0)))