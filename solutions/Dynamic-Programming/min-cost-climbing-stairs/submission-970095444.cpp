class Solution {
public:

    int solve(int n, vector<int> &cost, vector<int> &dp){
        if(n==0) return dp[n] = 0;
        if(n==1) return dp[n] = 0;
        if(dp[n]!=0) return dp[n];
        int oneStep = solve(n-1,cost,dp) + cost[n-1];
        
        int secondStep =  solve(n-2,cost,dp) + cost[n-2];

        return dp[n] = min(oneStep,secondStep);
    }

    int minCostClimbingStairs(vector<int>& cost) {
        int n = cost.size();
        vector<int> dp(n+1,0);
        int ans=  solve(n,cost,dp);
        return dp[n];
    }
};
