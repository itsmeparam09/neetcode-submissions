class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pro = 1
        zero_cnt = 0
        for num in nums:
            if num != 0:
                pro *= num
            else: 
                zero_cnt += 1
        if zero_cnt > 1:
            return [0] * len(nums)
        pro_arr = []
        for idx, num in enumerate(nums):
            if num != 0 and zero_cnt == 0:
                pro_arr.append(pro//num)
            elif num != 0 and zero_cnt != 0:
                pro_arr.append(0)
            elif num == 0:
                pro_arr.append(pro)
        return pro_arr


                



        
        