class Solution {
public:
    vector<int> plusOne(vector<int>& digits) {
        int size = digits.size();
        int carry = 1;
        int iterator = 0;
        while(iterator<size){
            digits[size-iterator-1]=digits[size-iterator-1]+carry;
            carry = digits[size-iterator-1]/10;
            digits[size-iterator-1]%=10;
            iterator++;
        }
        if(carry!=0) digits.insert(digits.begin(),carry);
        return digits;
    }
};
