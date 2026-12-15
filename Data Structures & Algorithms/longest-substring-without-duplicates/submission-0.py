class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        l = 0
        r = 0
        n = len(s)
        dist = set()
        while r < n:
            curr = s[r]
            while curr in dist:
                left = s[l]
                dist.discard(left)
                l+=1
            dist.add(curr)
            res = max(res, r - l + 1)
            r+=1
        return res