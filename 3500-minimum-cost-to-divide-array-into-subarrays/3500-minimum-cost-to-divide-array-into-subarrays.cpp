class Solution {
public:
    long long minimumCost(vector<int>& nums, vector<int>& cost, int k) {
        int n = nums.size();
        vector<long long> pn(n + 1), pc(n + 1), dp(n + 1, 1e18);
        for (int i = 0; i < n; ++i)
            pn[i + 1] = pn[i] + nums[i], pc[i + 1] = pc[i] + cost[i];
        dp[n] = 0;
        for (int l = n - 1; l >= 0; --l)
            for (int r = l; r < n; ++r)
                dp[l] = min(dp[l], pn[r + 1] * (pc[r + 1] - pc[l]) + k * (pc[n] - pc[l]) + dp[r + 1]);
        return dp[0];
    }
};