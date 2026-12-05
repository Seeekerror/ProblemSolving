class Solution {
    public String resultingString(String s) {
        Stack<Character> st = new Stack<>();
        for (int i = s.length() - 1; i >= 0; i--) {
            st.push(s.charAt(i));
        }
        Stack<Character> stk = new Stack<>();
        while (!st.isEmpty()) {
            char c = st.pop();
            if (!stk.isEmpty() &&
                (Math.abs(stk.peek() - c) == 1 ||
                 Math.abs(stk.peek() - c) == 25)) {
                stk.pop();
            } else {
                stk.push(c);
            }
        }
        StringBuilder sb = new StringBuilder();
        while (!stk.isEmpty()) {
            sb.append(stk.pop());
        }
        return sb.reverse().toString();

    }
}