class Solution {
public:

    int cntPaths(int m , int n, vector<vector<int>> &dp){
        if(m==0 && n==0) return dp[m][n]=1;
        if(m<0 || n<0) return 0;
        if(dp[m][n]!=-1) return dp[m][n];
        int up = cntPaths(m-1,n,dp);
        int left = cntPaths(m,n-1,dp);

        return dp[m][n] =  up+left;
    }

    int uniquePaths(int m, int n) {

        vector<vector<int>> dp(m, vector<int>(n,-1));
        int ans = cntPaths(m-1,n-1,dp);
        return dp[m-1][n-1];
    }
};
