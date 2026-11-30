class Cashier {
    int [][] arr;
    int [] ar = new int[2];
    int count = 0;
    public Cashier(int n, int discount, int[] products, int[] prices) {
        int m = products.length;
        arr = new int[m+1][2];
        for(int i = 0; i < m; i++){
            arr[i][0] = products[i];
            arr[i][1] = prices[i];
        }
        ar[0] = n;
        ar[1] = discount;
    }
    
    public double getBill(int[] product, int[] amount) {
        double res = 0;
        count++;

        for (int i = 0; i < product.length; i++) {
            for (int j = 0; j < arr.length; j++) {
                if (product[i] == arr[j][0]) {
                    res += amount[i] * arr[j][1];
                    break;
                }
            }
        }

        int dis = 0;

        if (count % ar[0] == 0) {
            dis = ar[1];
        }

        double ans = res * ((100.0 - dis) / 100);
        return ans;
    }
}

/**
 * Your Cashier object will be instantiated and called as such:
 * Cashier obj = new Cashier(n, discount, products, prices);
 * double param_1 = obj.getBill(product,amount);
 */