class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        idx_dict = {}
        for i in range(len(nums)):
            idx_dict[nums[i]]= i
        for j in range(len(nums)):
            diff = target - nums[j]
            if (diff in idx_dict) and idx_dict[diff] != j:
                return[j, idx_dict[diff]]




            
                