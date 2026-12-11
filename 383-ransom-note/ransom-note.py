class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(ransomNote) > len(magazine):
            return False

        count = [0] * 26
        ord_a = ord("a")

        for ch in magazine:
            count[ord(ch) - ord_a] += 1

        for ch in ransomNote:
            idx = ord(ch) - ord_a
            count[idx] -= 1
            if count[idx] < 0:
                return False

        return True