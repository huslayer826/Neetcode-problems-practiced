class Solution:
    def validPalindrome(self, s: str) -> bool:
        L = 0
        R = len(s) - 1

        def checkpalindrome(L,R):
            while L < R:
                if s[L] == s[R]:
                    L += 1
                    R -= 1
                else:
                    return False
            return True

        
        while L < R:
                if s[L] == s[R]:
                    L += 1
                    R -= 1
                else:
                    return checkpalindrome(L + 1, R) or checkpalindrome(L, R - 1)
        
        return True

        
            

        