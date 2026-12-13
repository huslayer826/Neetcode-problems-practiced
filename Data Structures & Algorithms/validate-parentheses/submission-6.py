class Solution:
    def isValid(self, s: str) -> bool:
        hash = {")": "(", "]": "[", "}": "{"}
        stk = []

        for c in s:
            if c in hash:
                if not stk:
                    return False
                if stk[-1] == hash[c]:
                    stk.pop()
                else:
                    return False
            else:
                stk.append(c)
            
        if not stk:
            return True
        else:
            return False





        