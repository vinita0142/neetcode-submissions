class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n=len(coins)
        dp=[[0]*(amount+1) for _ in range(n+1)]

        for i in range(n+1):
            dp[i][0]=1

        for i in range(n-1,-1,-1):
            for a in range(1,amount+1):
                skip=dp[i+1][a]

                take=0
                if a>=coins[i]:
                    take=dp[i][a-coins[i]]
                dp[i][a]=take+skip
        return dp[0][amount]
