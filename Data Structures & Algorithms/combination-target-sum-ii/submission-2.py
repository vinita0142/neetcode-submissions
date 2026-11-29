class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()

        result=[]
        combo=[]

        def dfs(i,rem):
            if rem==0:
                result.append(combo.copy())
                return
            if i==len(nums) or rem<0:
                return

            combo.append(nums[i])
            dfs(i+1,rem-nums[i])

            combo.pop()

            while i+1<len(nums) and nums[i]==nums[i+1]:
                i+=1
            dfs(i+1,rem)
        dfs(0,target)
        return result