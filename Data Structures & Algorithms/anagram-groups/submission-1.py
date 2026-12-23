class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ang_dict = {}
        for s in strs:
            s_sorted = "".join(sorted(s))
            if s_sorted not in ang_dict:
                ang_dict[s_sorted] = [s]
            else:
                ang_dict[s_sorted].append(s)
        return list(ang_dict.values())
            
            
