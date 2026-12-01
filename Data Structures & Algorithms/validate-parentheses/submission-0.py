class Solution:
    def isValid(self, s: str) -> bool:
        Serag = {')':'(', ']':'[', '}':'{'}
        #. s = "([{}])"
        stk = []
        for c in s:
            if c not in Serag:
                stk.append(c)
            
            elif not stk or stk[-1] != Serag[c]:
                return False
             
            else:
                stk.pop()

        return True if not stk else False
