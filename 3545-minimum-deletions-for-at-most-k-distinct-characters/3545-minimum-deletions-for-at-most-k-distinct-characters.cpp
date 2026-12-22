class Solution {
public:
    int minDeletion(string s, int k) {
        vector<int> f(26);
        for (char c : s) f[c - 'a']++;
        sort(f.rbegin(), f.rend());
        return accumulate(f.begin() + k, f.end(), 0);
    }
};