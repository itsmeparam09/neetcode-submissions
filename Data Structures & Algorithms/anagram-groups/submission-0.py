class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ang_dict = {}
        for item in strs:
            sorted_str = "".join(sorted(item))
            if sorted_str not in ang_dict:
                ang_dict[sorted_str] = [item]
            else:
                ang_dict[sorted_str].append(item)
        return list(ang_dict.values())
            
