class Solution {
private:
    int findPivot(vector<int> &arr, int start, int end, int n){
        while(start<=end){
            int mid = start + (end-start)/2;
            int next = (mid + 1)%n;
            int prev = (mid + n -1)%n;

            if(arr[mid]<=arr[next] && arr[mid]<=arr[prev]) return mid;
            else if(arr[0]<=arr[mid]) start = mid+1;
            else if(arr[mid]<=arr[end]) end = mid-1;
        }
        return 0;
    }

    int binarySearch(vector<int> &arr,int start, int end, int target){
        while(start<=end){
            int mid = start + (end-start)/2;
            if(arr[mid]==target) return mid;
            else if(arr[mid]>target) end = mid-1;
            else start = mid+1; 
        }
        return -1;
    }
public:
    int search(vector<int>& nums, int target) {
        int start = 0;
        int end = nums.size()-1;
        int n = nums.size();
        int pivot = findPivot(nums,start,end,n);
        int leftPivot = -1;
        if(pivot!=0) 
            leftPivot = binarySearch(nums,0,pivot-1,target);
        int rightPivot = binarySearch(nums,pivot,n-1,target);

        if(leftPivot!=-1) return leftPivot;
        else if(rightPivot!=-1) return rightPivot;
        else return -1;
    }
};
