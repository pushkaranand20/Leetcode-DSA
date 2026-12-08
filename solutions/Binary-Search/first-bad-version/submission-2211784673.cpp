// The API isBadVersion is defined for you.
// bool isBadVersion(int version);

class Solution {
public:
    int firstBadVersion(int n) {
        int low = 1, high = n, mid = 0, ans = -1;
        while(low < high){
            mid = low + (high-low)/2;
            if(isBadVersion(mid)){
                high = mid;
            } 
            else low = mid+1;
        }
        return low;
        
    }
};



/*
isbad ---> true, false
true when the version is bad, i.e all elements left to it will also be bad
false when version is okay, all elements to left will be okay

1 2 3 4 5
3 -> false, all element right of 3 is okay, 3 is the new left now
3 -> true, all elemetns to the left is bad, including 3

*/
