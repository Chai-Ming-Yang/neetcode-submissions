class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = mx = 0
        mn = prices[0]
        for p in prices:
            if p >= mx:
                mx = p
            else:
                res += mx - mn
                mn = mx = p
        return res + (mx-mn if mx > mn else 0)