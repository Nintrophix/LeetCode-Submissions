# 345. Reverse Vowels of a String (Easy)
# https://leetcode.com/problems/reverse-vowels-of-a-string/
# Submitted: 2027-01-01 23:46:16 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 8 ms (beats 79.0%) | Memory: 20.7 MB (beats 18.9%)

class Solution:
    def reverseVowels(self, s: str) -> str:
        chars = list(s)
        vowels = set('aeiouAEIOU')
        l, r = 0, len(chars) - 1

        while l < r:
            if chars[l] not in vowels:
                l += 1
            elif chars[r] not in vowels:
                r -= 1
            else:
                chars[l], chars[r] = chars[r], chars[l]
                l += 1
                r -= 1

        return ''.join(chars)
