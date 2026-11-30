class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res=[]
        path=[]
        visited=set()


        def dfs():
            if len(path)==len(nums):
                res.append(path.copy())
                return 
            for num in nums:
                if num not in visited:
                    visited.add(num)
                    path.append(num)
                    dfs()
                    path.pop()
                    visited.remove(num)
        dfs()
        return res