class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        
        check = ''
        for i in words:
            check += i
            if len(check) == len(s) and check == s:
                return True
        return False
            