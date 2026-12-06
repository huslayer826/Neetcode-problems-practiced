class Solution:
    def firstUniqChar(self, s: str) -> int:
        hash = {}

        for c in s:
            if c in hash:
                hash[c] += 1
            else:
                hash[c] = 1

        for i in range(len(s)):
            if hash[s[i]] == 1:
                return i

        return -1
        