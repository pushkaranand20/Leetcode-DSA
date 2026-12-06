class Solution {
public:
    void rotate(vector<int>& nums, int k) {
        if(nums.size()<2) return;
        k = k%nums.size();
        vector<int> temp;
        for(int i=nums.size()-k;i<nums.size();i++){
            temp.push_back(nums[i]);
        }
        for(int i=0;i<nums.size()-k;i++){
            temp.push_back(nums[i]);
        }
        nums=temp;
        return;
    }
};
