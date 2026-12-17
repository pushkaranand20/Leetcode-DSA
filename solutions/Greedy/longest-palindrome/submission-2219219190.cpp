class Solution {
public:
    int longestPalindrome(string s) {
        unordered_map<char,int> freq;
        for(int i=0;i<s.size();i++){
            freq[s[i]]++;
        }
        bool isOdd = false;
        int length = 0;
        for(auto it:freq){
            if(it.second%2!=0){
                isOdd = true;
                length+=it.second-1;
            }else{
                length+=it.second;
            }
        }
        return isOdd ? length+1 : length;
    }
};
