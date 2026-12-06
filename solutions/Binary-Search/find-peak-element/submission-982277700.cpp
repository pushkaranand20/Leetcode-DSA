class Solution {
public:
    int findPeakElement(vector<int>& nums) {
        // int size = nums.size();
        // if(size==1) return 0;
        // if(nums[0]>nums[1]) return 0;
        // if(nums[size-1]>nums[size-2]) return size-1;
        // for(int i=1;i<size-1;i++){
        //     if(nums[i]>nums[i-1] && nums[i]>nums[i+1]) return i;
        // }
        // return -1;   
        // BS on answer

        int start = 0;
        int end = nums.size()-1;
        int size = nums.size();
        if(size==1) return 0;
        while(start<=end){
            int mid = start + (end-start)/2;
            if(mid>0 && mid<size-1){
                if(nums[mid]>nums[mid-1] && nums[mid]>nums[mid+1]) return mid;
                else if(nums[mid]<nums[mid+1]) start = mid+1;
                else end = mid-1;
            }else{
                if(mid==0){
                    if(nums[mid]>nums[mid+1]) return mid;
                    else return mid+1;
                }else if(mid==size-1){
                    if(nums[mid]>nums[mid-1]) return mid;
                    else return mid-1;
                }
            }
        }
        return -1;
    }
};
