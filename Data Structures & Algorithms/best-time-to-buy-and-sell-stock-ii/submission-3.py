class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = mx = 0
        mn = prices[0]

        for p in prices:
            if p >= mx:
                mx = p
                continue
            res += mx - mn
            mn = mx = p

        return res + (mx - mn if mn < mx else 0)