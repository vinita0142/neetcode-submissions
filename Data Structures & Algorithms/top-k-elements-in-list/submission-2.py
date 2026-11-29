from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq=Counter(nums)

        elements=sorted(freq.items(),key=lambda x:x[1],reverse=True)
        
        return [num for num,count in elements[:k]]