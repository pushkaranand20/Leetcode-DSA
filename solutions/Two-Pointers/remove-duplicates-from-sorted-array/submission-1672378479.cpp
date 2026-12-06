class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
        if(nums.size()<2) return nums.size();
        int start = 0;
        int end = 1;
        int cnt = 1;
        while(end<nums.size()){
            if(nums[end]!=nums[start]){
                start++;
                nums[start]=nums[end];
                cnt++;
            }
            end++;
        }
        return cnt;
    }
};
