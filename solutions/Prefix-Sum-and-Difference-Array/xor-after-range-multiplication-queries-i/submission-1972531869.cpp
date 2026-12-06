class Solution {
public:
    static const int mod = 1e9+7;
    int xorAfterQueries(vector<int>& nums, vector<vector<int>>& queries) {
        for(int i=0;i<queries.size();i++){
            int idx = queries[i][0], end = queries[i][1], inc = queries[i][2], mul = queries[i][3];

            int j = idx;
            while(j<=end){
                nums[j] = 1ll * nums[j] * mul %(mod);
                j+=inc;
            }
        }

        int ans = nums[0];
        for(int i=1;i<nums.size();i++){
            ans = ans ^ nums[i];
        }

        return ans;
    }
};
