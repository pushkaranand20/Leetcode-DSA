class Solution {
public:
    long long maxTotalValue(vector<int>& nums, int k) {
        int minm = INT_MAX, maxm = INT_MIN;
        for(int i=0;i<nums.size();i++){
            minm = min(minm,nums[i]);
            maxm = max(maxm,nums[i]);
        }

        return (long long) (maxm-minm) * k;
    }
};
