class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
         l, r = 0, (len(numbers)-1)
         while l<r :
            small = numbers[l]
            big = numbers[r]
            if small + big == target:
                return [l+1, r+1]
            if small + big>target:
                r-=1
            else:
                l+=1
         return []

            