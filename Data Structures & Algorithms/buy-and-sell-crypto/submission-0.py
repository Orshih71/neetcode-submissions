class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low = math.inf
        best = 0
        for p in prices:
            low = min(low, p)
            best = max(p - low, best)
        
        return best