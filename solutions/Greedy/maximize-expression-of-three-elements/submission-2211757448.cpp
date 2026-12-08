class Solution {
public:
    int maximizeExpressionOfThree(vector<int>& nums) {
        int minm = 102, secmaxm = -101, maxm = -101;
        for(int i=0;i<nums.size();i++){
            if(nums[i] < minm) minm = nums[i];
            if(maxm < nums[i]){
                secmaxm = maxm;
                maxm = nums[i];
            }
            else if(nums[i]>secmaxm){
                secmaxm = nums[i];
            }
        }
        return maxm+secmaxm-minm;
    }
};
