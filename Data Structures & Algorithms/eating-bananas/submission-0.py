class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        hi = max(piles)
        lo = 1
        while lo <= hi:
            mid = lo + (hi - lo) // 2
            if self.canEat(piles, h, mid): 
                hi = mid - 1
            else: 
                lo = mid + 1
        return lo


    def canEat(self, piles: List[int], h: int, speed: int) -> bool:
        time = 0
        for p in piles:
            time += (p + speed - 1) // speed
        if time > h: 
            return False
        return True;