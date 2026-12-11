class Solution:
    def isValid(self, s: str) -> bool:
        hash = {")":"(", "]":"[", "}":"{"}
        stk = []
        
        for c in s:
            if c in hash:
                if not stk:
                    return False
                elif stk[-1] != hash[c]:
                    return False
                else:
                    stk.pop()
            else:
                stk.append(c)
        if stk:
            return False
        else:
            return True

                





        