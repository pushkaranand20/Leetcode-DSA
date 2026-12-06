class Solution {
public:
    int getMinDistance(vector<int>& nums, int target, int start) {
        int l=start, r=start;
        for(int i=0;i<nums.size();i++){
            if((l-i)>=0 && (nums[l-i]==target)) return i;

            if((r+i)<nums.size() && (nums[r+i]==target)) return i;
        }

        return 0;
    }
};
