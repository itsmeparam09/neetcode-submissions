class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        diff = 1
        maxDiff = 0
        for num in numSet:
            if num-1 not in numSet:
                diff = 1
                while num+diff in numSet:
                    diff+=1
                maxDiff = max(diff, maxDiff)
        
        return maxDiff
            





