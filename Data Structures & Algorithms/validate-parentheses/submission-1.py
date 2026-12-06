class Solution:
    def isValid(self, s: str) -> bool:
        hash = {')':'(', ']':'[', '}':'{'}
        stk = []

        for c in s:
            if c in hash:
                if len(stk) == 0:
                    return False
                if hash[c] != stk[-1]:
                    return False
                stk.pop()
            else:
                stk.append(c)
        if len(stk) == 0:
            return True
        else:
            return False

                
                

        