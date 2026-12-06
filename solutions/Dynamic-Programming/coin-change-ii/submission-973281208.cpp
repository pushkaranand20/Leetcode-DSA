class Solution {
public:

    // int calculateChange(int ind, int amount, vector<int> &coins,vector<vector<int>> &dp){
    //     if(amount==0) return dp[ind][amount] = 1;
    //     if(ind==0){
    //         if(amount%coins[ind]==0) return dp[ind][amount] =  1;
    //         else return dp[ind][amount] = 0;
    //     }
    //     if(dp[ind][amount!=0]) return dp[ind][amount];
    //     int notTake = calculateChange(ind-1,amount,coins,dp);
    //     int take = 0;
    //     if(coins[ind] <= amount){
    //         take = calculateChange(ind,amount-coins[ind],coins,dp); 
    //         // + calculateChange(ind,amount-coins[ind],coins);
    //     }

    //     return dp[ind][amount] = take+notTake;
    // }

    int change(int amount, vector<int>& coins) {
        int n = coins.size();
        vector<vector<int>> dp(n,vector<int>(amount+1,0));
        // return calculateChange(n-1,amount,coins,dp);

        for(int i=0;i<=amount;i++){
            if(i%coins[0]==0) dp[0][i] = 1;
            else dp[0][i] = 0;
        }

        for(int i=1;i<n;i++){
            for(int j=0;j<=amount;j++){
                int notTake = dp[i-1][j];
                int take = 0;
                if(coins[i]<=j) take = dp[i][j-coins[i]];

                dp[i][j] = take+notTake;
            }
        }

        return dp[n-1][amount];
    }
};
