class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        idxDict = {}
        for idx, num in enumerate(nums):
            idxDict[num] = idx
        idxLst = []
        for i, number in enumerate(nums):
            diff = target - number
            if(diff in idxDict):
                if(i != idxDict[diff]):
                    idxLst.append(i)
                    idxLst.append(idxDict[diff])
                    return idxLst




