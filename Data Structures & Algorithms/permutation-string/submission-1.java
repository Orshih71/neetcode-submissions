class Solution {
    /*
    a b c
    a c b
    b a c
    b c a
    c a b
    c b a

    

    */
    public boolean checkInclusion(String s1, String s2) {
        int n = s1.length();
        int m = s2.length();
        if(n > m) return false;

        int[] freq1 = new int[26];
        int[] freq2 = new int[26];
        for(int i = 0; i < n; i++) {
            freq1[s1.charAt(i) - 'a']++;
            freq2[s2.charAt(i) - 'a']++;
        }

        if(Arrays.equals(freq1,freq2)) return true;
        
        int l = 0;
        int r = n;
        while(r < m) {
            freq2[s2.charAt(r) - 'a']++;
            freq2[s2.charAt(l) - 'a']--;
            if(Arrays.equals(freq1, freq2)) return true;
            r++;
            l++;
        }
        return false;
    }
}
