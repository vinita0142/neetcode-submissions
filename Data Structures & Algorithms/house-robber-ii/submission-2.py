class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]

        def rob_linear(arr):
            n=len(arr)
            dp=[0]*(n+2)

            for i in range(n-1,-1,-1):
                rob=arr[i]+dp[i+2]
                skip=dp[i+1]
                dp[i]=max(rob,skip)
            return dp[0]
        return max(rob_linear(nums[:-1]),rob_linear(nums[1:]))

        