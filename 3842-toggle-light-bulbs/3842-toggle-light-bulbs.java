class Solution {
    public List<Integer> toggleLightBulbs(List<Integer> bulbs) {
        boolean[] flag = new boolean[101];
        for (int bulb : bulbs) {
            flag[bulb] = !flag[bulb];
        }   

        List<Integer> ans = new ArrayList<>();
        for (int i=1; i<=100; i++) {
            if (flag[i]) {
                ans.add(i);
            }
        }

        return ans;
    }
}