class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numToFreq = {}
        for num in nums:
            if num not in numToFreq:
                numToFreq[num] = 1
            else:
                numToFreq[num] += 1
                return True
        return False

