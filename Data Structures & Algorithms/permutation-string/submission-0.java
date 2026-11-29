class Solution {
    /*
    a b c
    a c b
    b a c
    b c a
    c a b
    c b a

    

    */
    private boolean checkMatch(int[] freq1, int[] freq2){
        for(int i = 0; i < 26; i++){
            if(freq1[i] != freq2[i]) return false;
        }
        return true;
    }
    public boolean checkInclusion(String s1, String s2) {
        int n = s1.length();
        int m = s2.length();
        if(n > m) return false;

        int[] freq = new int[26];
        for(int i = 0; i < n; i++) {
            freq[s1.charAt(i) - 'a']++;
        }

        int r = n - 1;
        int[] freq2 = new int[26];
        int l = 0;
        while(l < r){
            freq2[s2.charAt(l) - 'a']++;
            l++;
        }
        while(r < m) {
            freq2[s2.charAt(r) - 'a']++;
            if(checkMatch(freq, freq2)) return true;
            else freq2[s2.charAt(r-n+1) - 'a']--;
            r++;
        }
        return false;
    }
}
