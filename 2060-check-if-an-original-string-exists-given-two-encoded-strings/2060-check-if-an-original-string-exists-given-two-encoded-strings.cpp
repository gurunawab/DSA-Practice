class Solution {
    bool vis[41][41][2000] = {};
    bool dfs(int i, int j, int d, string& s1, string& s2) {
        if (i == s1.size() && j == s2.size()) return d == 0;
        if (vis[i][j][d + 1000]) return false;
        vis[i][j][d + 1000] = true;
        if (i < s1.size() && isdigit(s1[i])) {
            for (int k = i, v = 0; k < s1.size() && isdigit(s1[k]); ++k)
                if (dfs(k + 1, j, d - (v = v * 10 + s1[k] - '0'), s1, s2)) return true;
        } else if (j < s2.size() && isdigit(s2[j])) {
            for (int k = j, v = 0; k < s2.size() && isdigit(s2[k]); ++k)
                if (dfs(i, k + 1, d + (v = v * 10 + s2[k] - '0'), s1, s2)) return true;
        } else if (d > 0) return i < s1.size() && dfs(i + 1, j, d - 1, s1, s2);
        else if (d < 0) return j < s2.size() && dfs(i, j + 1, d + 1, s1, s2);
        else return i < s1.size() && j < s2.size() && s1[i] == s2[j] && dfs(i + 1, j + 1, 0, s1, s2);
        return false;
    }
public:
    bool possiblyEquals(string s1, string s2) {
        return dfs(0, 0, 0, s1, s2);
    }
};