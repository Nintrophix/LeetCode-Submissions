class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        arr = [0] * 26
        left = 0
        max_freq = 0
        ord_a = ord("A")
        n = len(s)

        for right in range(n):
            idx = ord(s[right]) - ord_a
            count = arr[idx] + 1
            arr[idx] = count
            if count > max_freq:
                max_freq = count

            if (right - left + 1) - max_freq > k:
                arr[ord(s[left]) - ord_a] -= 1
                left += 1

        return n - left