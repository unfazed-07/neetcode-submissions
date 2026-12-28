class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minn = prices[0]
        res = 0

        for price in prices:
            minn = min(minn, price)
            res = max(price - minn, res)

        return res
