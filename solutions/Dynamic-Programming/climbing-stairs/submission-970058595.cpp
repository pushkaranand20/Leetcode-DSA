class Solution {
public:

    // int solve(int n, vector<int> &dp){
    //     if(n==0) return dp[n] = 1;
    //     if(n==1) return dp[n] = 1;

    //     if(dp[n]!=-1) return dp[n];
    //     int ss = solve(n-1,dp);
    //     int ds = solve(n-2,dp);

    //     return dp[n] = ss+ds;
    // }

    // memoization

    int climbStairs(int n) {
        vector<int> dp(n+1,-1);
        // int ans = solve(n,dp);
        // return dp[n];

        // tabulation;
        // dp[0] = 1;
        // dp[1] = 1;

        // space optimisation
        int prev2 = 1;
        int prev = 1;
        int curr = 0;

        for(int i=2;i<=n;i++){
            // dp[i] = dp[i-1] + dp[i-2];
            curr = prev + prev2;
            prev2 = prev;
            prev=  curr;
        }
        return prev;
    }
};
