class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = {}
        for num in nums:
            if num not in freq_dict:
                freq = nums.count(num)
                freq_dict[num] = freq
            else:
                continue
        arr = []
        for n, f in freq_dict.items():
            arr.append([f, n])
        arr.sort(reverse = True)
        top = []
        n = 0
        while len(top) < k:
            top.append(arr[n][1])
            n = n + 1
        return top



        
        
