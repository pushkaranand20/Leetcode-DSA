class Solution {
public:

    int solve(int n, int m, string &s1, string &s2,vector<vector<int>> &dp){
        if(n<0) return m+1;
        if(m<0) return n+1;
        if(dp[n][m]!=-1) return dp[n][m];
        if(s1[n]==s2[m]){
            return dp[n][m] = 0 + solve(n-1,m-1,s1,s2,dp);
        }

        return dp[n][m] = 1 + min(solve(n,m-1,s1,s2,dp),min(solve(n-1,m-1,s1,s2,dp),solve(n-1,m,s1,s2,dp)));
    }

    int minDistance(string word1, string word2) {
        int n = word1.size();
        int m = word2.size();
        if(n==0 && m==0) return 0;
        else if(n==0) return m;
        else if(m==0) return n;
        vector<vector<int>> dp(n,vector<int>(m,-1));
        solve(n-1,m-1,word1,word2,dp);
        return dp[n-1][m-1];
    }
};
