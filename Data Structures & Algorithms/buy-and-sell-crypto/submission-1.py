class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        result = 0
        L, R = 0, 1

        while R < len(prices):
            # calculate profit if price at L is lower than at R
            if prices[L] < prices[R]:
                profit = prices[R] - prices[L]
                result = max(result, profit)
            # price at R is a cheaper or equal buy price
            # R becomes the new L
            else:
                L = R
            R += 1

        # Time: O(n)
        #   where n is the number of input prices
        # Space: O(1)
        return result