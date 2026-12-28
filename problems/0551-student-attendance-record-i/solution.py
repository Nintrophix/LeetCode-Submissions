# 551. Student Attendance Record I (Easy)
# https://leetcode.com/problems/student-attendance-record-i/
# Submitted: 2026-12-11 12:10:05 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(1) (estimated)
# Runtime: 0 ms | Memory: 19.2 MB

class Solution:
    def checkRecord(self, s: str) -> bool:
        A, L = 0, 0
        for i in s:
            if i == 'A':
                A += 1
                if A>=2:
                    return False
            if i == 'L':
                L += 1
                if L >= 3:
                    return False
            else:
                L = 0
        return True
