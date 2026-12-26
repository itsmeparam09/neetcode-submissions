class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        l = 0
        r = len(nums) - 1
        sumLst = []
        for i in range(len(nums)):
            tmpl = l
            tmpr = r
            num = nums[i]
            while tmpl < tmpr:
                if num + nums[tmpl] + nums[tmpr] == 0 and i != tmpl and i != tmpr:
                    tmpLst = [num, nums[tmpl], nums[tmpr]]
                    tmpLst.sort()
                    if tmpLst not in sumLst:
                        sumLst.append(tmpLst)
                if num + nums[tmpl] + nums[tmpr] > 0:
                    tmpr-=1
                else:
                    tmpl+=1
        return sumLst
                 