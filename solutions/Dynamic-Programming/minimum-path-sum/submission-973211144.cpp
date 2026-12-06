class Solution {
public:

    // int f(int ind1, int ind2, vector<vector<int>> &grid, vector<vector<int>> &dp){
    //     if(ind1==0 && ind2==0) return dp[ind1][ind2] = grid[ind1][ind2];
    //     if(ind1<0 || ind2<0) return 1e9;
    //     if(dp[ind1][ind2]!=-1) return dp[ind1][ind2];
    //     int up = grid[ind1][ind2] + f(ind1-1,ind2,grid,dp);
    //     int left = grid[ind1][ind2] + f(ind1,ind2-1,grid,dp);

    //     return dp[ind1][ind2] = min(up,left);

    // }

    int minPathSum(vector<vector<int>>& grid) {
        int m = grid.size();
        int n = grid[0].size();
        vector<vector<int>> dp(m,vector<int>(n,0));
        // f(m-1,n-1,grid,dp);
        // return dp[m-1][n-1];

        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(i==0 && j==0) {
                    dp[i][j] = grid[0][0];
                }else{
                    int up = INT_MAX;
                    int left = INT_MAX;
                    if(i>0) up = grid[i][j]+dp[i-1][j];
                    if(j>0) left = grid[i][j]+dp[i][j-1];

                    dp[i][j] = min(up,left); 
                }
            }
        }

        return dp[m-1][n-1];
    }
};
