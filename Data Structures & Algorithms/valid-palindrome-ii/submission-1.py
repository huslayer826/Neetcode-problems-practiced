class Solution:
    def validPalindrome(self, s: str) -> bool:

        def helpercheck(L, R):
            while L < R:
                if s[L] == s[R]:
                    L += 1
                    R -= 1
                else:
                  return False
            return True

        

        L = 0
        R = len(s) - 1

        while L < R:
            if s[L] == s[R]:
                    L += 1
                    R -= 1
            else:
                return helpercheck(L + 1, R) or helpercheck(L, R - 1)

        
        return True
            

        