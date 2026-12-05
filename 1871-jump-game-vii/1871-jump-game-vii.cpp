class Solution {
public:
    bool canReach(string s, int minJump, int maxJump) {
        int n = s.length();
        if (s[n - 1] == '1') return false;

        vector<bool> dp(n, false);
        dp[0] = true;

        int reachable_in_window = 0;

        for (int i = 1; i < n; ++i) {
            // Add the index entering the valid jump window [i - maxJump, i - minJump]
            if (i >= minJump && dp[i - minJump]) {
                reachable_in_window++;
            }
            // Remove the index leaving the valid jump window
            if (i > maxJump && dp[i - maxJump - 1]) {
                reachable_in_window--;
            }

            // Current index is reachable if it's '0' and at least one previous valid jump source exists
            if (s[i] == '0' && reachable_in_window > 0) {
                dp[i] = true;
            }
        }

        return dp[n - 1];
    }
};