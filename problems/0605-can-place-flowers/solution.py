# 605. Can Place Flowers (Easy)
# https://leetcode.com/problems/can-place-flowers/
# Submitted: 2027-01-01 00:02:34 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(1) (estimated)
# Runtime: 6 ms (beats 85.5%) | Memory: 20 MB (beats 5.7%)

class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if n <= 0:
            return True
        for i in range(len(flowerbed)):
            if (flowerbed[i] == 0 and (i == 0 or flowerbed[i-1] == 0) and (i == len(flowerbed) - 1 or flowerbed[i+1] == 0)):
                flowerbed[i] = 1
                n -= 1
                if n == 0:
                    return True
        return False
