class Solution {
public:

    int solve(int n, vector<int> &dp){
        if(n==0) return dp[n] = 1;
        if(n==1) return dp[n] = 1;

        if(dp[n]!=-1) return dp[n];
        int ss = solve(n-1,dp);
        int ds = solve(n-2,dp);

        return dp[n] = ss+ds;
    }

    int climbStairs(int n) {
        vector<int> dp(n+1,-1);
        int ans = solve(n,dp);
        return dp[n];
    }
};
