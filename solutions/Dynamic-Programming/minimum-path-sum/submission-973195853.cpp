class Solution {
public:

    int f(int ind1, int ind2, vector<vector<int>> &grid, vector<vector<int>> &dp){
        if(ind1==0 && ind2==0) return dp[ind1][ind2] = grid[ind1][ind2];
        if(ind1<0 || ind2<0) return 1e9;
        if(dp[ind1][ind2]!=-1) return dp[ind1][ind2];
        int up = grid[ind1][ind2] + f(ind1-1,ind2,grid,dp);
        int left = grid[ind1][ind2] + f(ind1,ind2-1,grid,dp);

        return dp[ind1][ind2] = min(up,left);

    }

    int minPathSum(vector<vector<int>>& grid) {
        int m = grid.size();
        int n = grid[0].size();
        vector<vector<int>> dp(m,vector<int>(n,-1));
        f(m-1,n-1,grid,dp);
        return dp[m-1][n-1];
    }
};
