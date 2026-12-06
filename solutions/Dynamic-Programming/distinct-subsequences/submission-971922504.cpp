class Solution {
public:

    // int solve(int n, int m, string s, string t,vector<vector<int>> &dp){
    //     if(m<0) return 1;
    //     if(n<0) return 0;
    //     if(dp[n][m]!=-1) return dp[n][m];
    //     if(s[n]==t[m]){
    //         return dp[n][m] = solve(n-1,m,s,t,dp) + solve(n-1,m-1,s,t,dp);
    //     }

    //     return dp[n][m] = solve(n-1,m,s,t,dp);
    // }

    int numDistinct(string s, string t) {
        int n = s.size();
        int m = t.size();

        vector<vector<double>> dp(n+1,vector<double>(m+1,0));

        // solve(n-1,m-1,s,t,dp);
        for(int i=0;i<=n;i++) dp[i][0] = 1;

        for(int i=1;i<=n;i++){
            for(int j=1;j<=m;j++){
                if(s[i-1]==t[j-1]){
                    dp[i][j] = dp[i-1][j] + dp[i-1][j-1];
                }else{
                    dp[i][j] = dp[i-1][j];
                }
            }
        }
        return int(dp[n][m]);
    }
};
