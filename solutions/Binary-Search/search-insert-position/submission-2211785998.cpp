class Solution {
public:
    int searchInsert(vector<int>& nums, int target) {
        int pos = 0;
        for(int i=0;i<nums.size();i++){
            if(nums[i]==target) return pos;
            if(nums[i]>target) return pos;
            pos ++;
        }
        return pos;
    }
};
