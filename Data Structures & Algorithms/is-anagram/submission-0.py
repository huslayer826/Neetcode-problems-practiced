class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countT = {}
        countS = {}
        if len(t) != len(s):
            return False
        
        for c in s:
            if c in countS:
                countS[c] += 1
            else:
                countS[c] = 1

        for c in t:
            if c in countT:
                countT[c] += 1
            else:
                countT[c] = 1

      

        if countT == countS:
            return True
        return False
        