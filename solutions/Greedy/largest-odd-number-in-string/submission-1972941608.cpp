class Solution {
public:
    string largestOddNumber(string num) {
        int l=0, r=num.size()-1;
        while(r>=l && int(num[r])%2==0) r--;
        if(num[l] != '0') num.substr(l,(r-l+1));
        while(num[l] == '0') l++;
        return num.substr(l,(r-l+1));
    }
};
