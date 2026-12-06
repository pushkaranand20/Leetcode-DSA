class Solution {
public:
    void moveZeroes(vector<int>& nums) {
        if(nums.size()<2) return;
        int start = 0;
        int end = 1;
        while(end<nums.size()){
            if(nums[end]==0 && nums[start]==0) end++;
            else if(nums[end]!=0 && nums[start]==0){
                swap(nums[start],nums[end]);
                end++;
                start++;
            }else{
                end++;
                start++;
            }
            
        }
        return;
    }
};
