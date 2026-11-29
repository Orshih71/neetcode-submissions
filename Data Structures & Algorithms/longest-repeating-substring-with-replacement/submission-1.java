class Solution {

    /*
    k = 2
    s -> XYYX -> XXXX, YYYY -> 4

    s -> XYYC 

    s -> AAABABB

    s -> A

    s -> AAA

    s -> ABC


    l = 0
    r = 0;

    freq = {
        X: 1
        Y: 2
        C: 1
    }
    maxFreq = 2

    freq.size > k

    ans = r - l + 1 -> 4

    r < n

    ans = Math.max(ans, r - l + 1);

    
    */


    public int characterReplacement(String s, int k) {
        int l = 0;
        int r = 0;
        int ans = 0;
        int n = s.length();
        Map<Character, Integer> freq = new HashMap<>();
        int maxFreq = 0;
        while(r < n) {
            char curr = s.charAt(r);
            freq.put(curr, freq.getOrDefault(curr, 0) + 1);
            maxFreq = Math.max(maxFreq, freq.get(curr));
            while((r - l + 1) - maxFreq > k) {
                char left = s.charAt(l);
                freq.put(left, freq.get(left) - 1);
                if(freq.get(left) == 0)
                    freq.remove(left);
                l++;
            }
            ans = Math.max(ans, r - l + 1);
            r++;
        }
        return ans;
    }






















}
