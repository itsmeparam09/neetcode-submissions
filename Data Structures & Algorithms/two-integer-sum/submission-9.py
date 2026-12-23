class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_dict = {}
        for idx, num in enumerate(nums):
            num_dict[num] = idx
        idx_lst = []
        for i, n in enumerate(nums):
            diff = target - n
            if diff in num_dict and i != num_dict[diff]:
                return [i, num_dict[diff]]
        return []






            
                