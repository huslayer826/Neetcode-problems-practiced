class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        L = 0
        R = 1
        most = 0

        while R < len(prices):
            if prices[R] > prices[L]:
               profit = prices[R] - prices[L]
               if profit > most:
                most = profit
            else:
                L = R
            R += 1
                
        
        return most

        