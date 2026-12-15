class TimeMap:

    def __init__(self):
        self.cache = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if not key in self.cache:
            self.cache[key] = []
        self.cache[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        values = self.cache.get(key, [])
        res = ""
        lo = 0
        hi = len(values) - 1
        while lo <= hi: 
            mid = lo + (hi - lo) // 2
            if values[mid][1] <= timestamp:
                res = values[mid][0]
                lo = mid + 1
            else:
                hi = mid - 1
        return res
