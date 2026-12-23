class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_dict = {}
        for idx, num in enumerate(nums):
            num_dict[num] = idx
        max_len = 0
        for num in num_dict:
            if (num-1) not in num_dict:
                dist = 1
                while num+dist in num_dict:
                    dist+=1
                max_len = max(max_len, dist)

        return max_len
            

            

