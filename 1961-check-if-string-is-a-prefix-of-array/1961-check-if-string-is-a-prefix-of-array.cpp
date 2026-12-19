class Solution {
public:
    bool isPrefixString(string s, vector<string>& words) {
        string t;
        for (auto& w : words)
            if ((t += w) == s) return true;
        return false;
    }
};