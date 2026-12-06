class Solution {
public:
    int findMaxConsecutiveOnes(vector<int>& nums) {
        int start=0,end=0;
        int cnt = 0;
        int ans = 0;
        while(end<nums.size()){
            if(nums[end]==1){
                cnt++;
                end++;
            }else{
                ans = max(cnt,ans);
                cnt=0;
                start = end+1;
                end++;
            }
        }
        ans = max(cnt,ans);
        return ans;
    }
};
