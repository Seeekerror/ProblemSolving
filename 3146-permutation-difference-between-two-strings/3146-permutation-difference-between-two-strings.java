class Solution {
    public int findPermutationDifference(String s, String t) {
        HashMap<Character, Integer> map = new HashMap<>();
        for(int i = 0;i < s.length(); i++){
            map.put(s.charAt(i) , i);
        }
        int cost = 0;
        for(int i = 0;i < s.length(); i++){
            if(map.containsKey(t.charAt(i))){
                cost += Math.abs(i - map.get(t.charAt(i)));
            }
        }
        return cost;
    }
}