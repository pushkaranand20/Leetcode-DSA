class Solution {
public:
    int repeatedNTimes(vector<int>& nums) {
        int repeatedNum;
        sort(nums.begin(),nums.end());
        for(int i=1;i<nums.size();i++){
            if(nums[i]==nums[i-1]) repeatedNum = nums[i];
        }
        return repeatedNum;
    }
};
