# 605. Can Place Flowers (Easy)
# https://leetcode.com/problems/can-place-flowers/
# Submitted: 2026-12-31 23:59:12 +05:30 | Wrong Answer
# Time: O(n) (estimated) | Space: O(1) (estimated)
# Runtime: – | Memory: –

class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if n<=0:
            return True
        bed = [0] + flowerbed + [0]
        for i in range(1, len(flowerbed)-1):
            if bed[i] == 0 and bed[i-1] == 0 and bed[i+1] == 0:
                bed[i] = 1
                n -= 1
        return n<= 0
