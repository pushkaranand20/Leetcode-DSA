class Solution {
public:
    bool canAliceWin(vector<int>& nums) {
        int singleDigitSum =0, doubleDigitSum=0;
        calculateSum(singleDigitSum,doubleDigitSum,nums);
        if(singleDigitSum!=doubleDigitSum)
            return true;
        return false;
    }

    void calculateSum(int &singleDigitSum,int &doubleDigitSum,vector<int> &nums){
        for(int digit:nums){
            if(digit < 10){
                singleDigitSum+=digit;
            }else{
                doubleDigitSum+=digit;
            }
        }
    }
};
