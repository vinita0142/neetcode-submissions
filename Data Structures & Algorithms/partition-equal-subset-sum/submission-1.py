class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total=sum(nums)
        if total%2==1:
            return False
        target=total//2
        n=len(nums)
        dp=[[False] * (target+1) for _ in range(n+1)]

        #dp[i][t] -> whether we can form sum t using elements from index i onwards
        for i in range(n+1):
            dp[i][0]=True

        
        for i in range(n-1,-1,-1):
            for t in range(1,target+1):
                skip=dp[i+1][t]
                take=False

                if t>=nums[i]:
                    take=dp[i+1][t-nums[i]]
                dp[i][t]=take or skip
        return dp[0][target]