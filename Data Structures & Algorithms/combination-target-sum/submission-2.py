class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result=[]
        combination=[]


        def dfs(i,rem):
            if rem==0:
                result.append(combination.copy())
                return
            if i==len(nums) or rem<0:
                return
            

            #include

            combination.append(nums[i])
            dfs(i,rem-nums[i])

            #backtrack
            combination.pop()
            dfs(i+1,rem)
        dfs(0,target)
        return result