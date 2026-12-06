class Solution {
public:
    string countAndSay(int n) {
        if(n==1) return "1";
        string sayOfPred = countAndSay(n-1);
        string temp = "";
        map<char,int> mp;
        for(int i=0;i<sayOfPred.size();i++){
            mp[sayOfPred[i]]++;
            if(sayOfPred[i]!=sayOfPred[i+1] || i==sayOfPred.size()-1){
                temp = temp + to_string(mp[sayOfPred[i]]);
                temp = temp + sayOfPred[i];
                mp[sayOfPred[i]] = 0;
            }
        }
        return temp;
    }
};
