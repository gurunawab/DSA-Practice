class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {
        long long res = 0;
        for (int i = 0; i < nums.size(); ++i) {
            int mn = nums[i], mx = nums[i];
            for (int j = i + 1; j < nums.size(); ++j) {
                mn = min(mn, nums[j]);
                mx = max(mx, nums[j]);
                res += mx - mn;
            }
        }
        return res;
    }
};