class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash = {}

        for word in strs:
            sortedword = "".join(sorted(word))
            if sortedword in hash:
                hash[sortedword].append(word)
            else:
                hash[sortedword] = [word]

        return list(hash.values())




        