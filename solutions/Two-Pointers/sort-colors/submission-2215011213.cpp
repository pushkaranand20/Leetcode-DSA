class Solution {
public:
    void sortColors(vector<int>& nums) {
        int counter_red = 0, counter_white = 0, counter_blue = 0;
        for(int i=0;i<nums.size();i++){
            if(nums[i]==0) counter_red++;
            else if (nums[i]==1) counter_white++;
            else counter_blue++;
        }
        for(int i=0;i<nums.size();i++){
            if(counter_red > 0) {
                nums[i]=0;
                counter_red--;
            }else if(counter_white > 0){
                nums[i]=1;
                counter_white--;
            }else{
                nums[i]=2;
                counter_blue--;
            }
        }
        return;
        
    }
};
