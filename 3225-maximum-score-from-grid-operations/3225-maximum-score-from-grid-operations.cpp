class Solution {
public:
    long long maximumScore(vector<vector<int>>& grid) {
        int n = grid.size();
        
    
        vector<vector<long long>> prefix(n, vector<long long>(n + 1, 0));
        for (int j = 0; j < n; ++j) {
            for (int i = 0; i < n; ++i) {
                prefix[j][i + 1] = prefix[j][i] + grid[i][j];
            }
        }

        
        vector<long long> dp_inc(n + 1, 0), dp_dec(n + 1, 0);

        for (int j = 1; j < n; ++j) {
            vector<long long> next_inc(n + 1, 0), next_dec(n + 1, 0);

            
            long long best_from_inc = 0;
            for (int h = 0; h <= n; ++h) {
                
                best_from_inc = max(best_from_inc, dp_inc[h] - prefix[j - 1][h]);
                next_inc[h] = max(next_inc[h], best_from_inc + prefix[j - 1][h]);
            }

            
            for (int curr_h = 0; curr_h <= n; ++curr_h) {
                for (int prev_h = 0; prev_h <= curr_h; ++prev_h) {
                    long long gain_prev = prefix[j - 1][curr_h] - prefix[j - 1][prev_h];
                  
                    next_inc[curr_h] = max(next_inc[curr_h], dp_inc[prev_h] + gain_prev);
                    
                    next_inc[curr_h] = max(next_inc[curr_h], dp_dec[prev_h]);
                }
            }

           
            long long best_prev = 0;
            for (int prev_h = n; prev_h >= 0; --prev_h) {
                if (prev_h < n) {
                    int curr_h = prev_h;
                    next_dec[curr_h] = best_prev - prefix[j][curr_h];
                }
                long long val = max(dp_inc[prev_h], dp_dec[prev_h]) + prefix[j][prev_h];
                best_prev = max(best_prev, val);
            }

            dp_inc = move(next_inc);
            dp_dec = move(next_dec);
        }

        long long ans = 0;
        for (int h = 0; h <= n; ++h) {
            ans = max({ans, dp_inc[h], dp_dec[h]});
        }
        return ans;
    }
};