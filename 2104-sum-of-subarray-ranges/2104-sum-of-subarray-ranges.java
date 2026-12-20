class Solution {
    public long subArrayRanges(int[] nums) {
        long ans = 0;
        for (int i = 0; i < nums.length; i++) {
            int max = Integer.MIN_VALUE;
            int min = Integer.MAX_VALUE;
            for (int k = i; k >= 0; k--) {
                min = Math.min(nums[k], min);
                max = Math.max(nums[k], max);
                ans += (long)(max - min);
            }

        }
        return ans;
    }
}