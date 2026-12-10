class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        arr = [0] * 26
        left = 0
        max_len = 0
        max_freq = 0
        ord_a = ord("A")

        for right, ch in enumerate(s):
            idx = ord(ch) - ord_a
            arr[idx] += 1
            if arr[idx] > max_freq:
                max_freq = arr[idx]

            while (right - left + 1) - max_freq > k:
                left_idx = ord(s[left]) - ord_a
                arr[left_idx] -= 1
                left += 1

            window_len = right - left + 1
            if window_len > max_len:
                max_len = window_len

        return max_len