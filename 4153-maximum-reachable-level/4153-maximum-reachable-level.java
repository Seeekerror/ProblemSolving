class Solution {
    public int maxLevel(int x, int fastRate, int slowRate, int t) {
        int ans = 0;
        while(x < 100){
            if(x < 70){
                if(Math.abs(t - ans) < fastRate){
                    break;
                }
                x++;
                ans+=fastRate;
            }else{
                if(Math.abs(t - ans) < slowRate){
                    break;
                }
                x++;
                ans+=slowRate;
            }
        }
        return x;
    }
}