class Solution {
public:
    int repeatedNTimes(vector<int>& nums) {
        unordered_map<int,int> mp;
        for(int i=0;i<nums.size();i++){
            if(mp[nums[i]]!=0) return nums[i];
            mp[nums[i]]=1;
        }
        return -1;
    }
};
