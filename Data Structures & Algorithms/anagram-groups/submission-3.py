class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anDict = {}

        for string in strs:
            sortedStr = "".join(sorted(list(string)))
            if sortedStr in anDict:
                anDict[sortedStr].append(string)
            else:
                anDict[sortedStr] = [string]
        return list(anDict.values())


