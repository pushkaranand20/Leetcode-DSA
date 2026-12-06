class Solution {
public:
    int majorityElement(vector<int>& nums) {
        sort(nums.begin(),nums.end());
        int majority = nums.size()/2;
        int ans = nums[0];
        int cnt = 1;
        for(int i=1;i<nums.size();i++){
            if(nums[i]!=nums[i-1]) cnt=1;
            cnt++;
            if(cnt > majority) return nums[i];
        }
        return ans;
    }
};
