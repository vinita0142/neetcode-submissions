class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit=0
        minprice=float("inf")

        for price in prices:
            minprice=min(price,minprice)
            profit=price-minprice
            maxprofit=max(maxprofit,profit)
        return maxprofit
