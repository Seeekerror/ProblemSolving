class Solution {
    public int longestOnes(int[] nums, int k) {
        int l = 0 ,r = 0;
        int len = 0;
        int one=0;
        int zero=0;
        while(r < nums.length){
            if(nums[r] == 0) zero++;
            if(nums[r] == 1) one++;
            while(zero > k){
                if(nums[l] == 0) zero--;
                l++;
            }
            len = Math.max(len,r-l+1);
            r++;
        }
        return len;
    }
}