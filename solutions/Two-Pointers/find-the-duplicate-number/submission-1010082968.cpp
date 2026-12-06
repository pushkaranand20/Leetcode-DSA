class Solution {
public:
    int findDuplicate(vector<int>& nums) {
        // using n natural number sum method
        // int n = nums.size()-1;
        // n = n*(n+1)/2;
        // int sum = 0;
        // for(auto it: nums){
        //     sum += it;
        // }
        // return sum-n;

        map<int,int> mp;
        for(int i=0;i<nums.size();i++){
            if(mp.find(nums[i])!=mp.end()) return nums[i];
            else mp[nums[i]] = 1;
        }
        return -1;
    }
};
