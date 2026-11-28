class Solution {
    public long countValidSubstrings(String s) {
        long ans = 0;
        int n = s.length();
        int l = 0;
        int r = 0;
        while(r < n){
            if(r >= 2 && s.charAt(r-2) == 'a' && s.charAt(r-1) == 'b' && s.charAt(r) == 'c'){
                l = r - 1;
            }
            ans += (r-l+1);
            r++;
        }
        return ans;
    }
}