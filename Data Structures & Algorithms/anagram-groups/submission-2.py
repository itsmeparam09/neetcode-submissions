class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strDict = {}
        for item in strs:
            string = "".join(sorted(item))
            if string not in strDict:
                strDict[string] = [item]
            else:
                strDict[string].append(item)
        return list(strDict.values())
