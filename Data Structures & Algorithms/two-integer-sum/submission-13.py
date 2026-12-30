class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numDict = {}
        for i, num in enumerate(nums):
            numDict[num] = i
        
        for idx, n in enumerate(nums):
            diff = target - n
            if diff in numDict and idx != numDict[diff]:
                return [idx, numDict[diff]]

            




