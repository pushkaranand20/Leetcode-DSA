class Solution {
public:
    int lengthOfLastWord(string s) {
        int ans = 0, cnt=0;
        for(int i=0;i<s.size();i++){
            if(s[i]==' '){
                if (cnt > 0) ans = cnt;
                cnt=0;
            }
            else{
                cnt++;
            }
        }
        return cnt == 0 ? ans : cnt;
    }
};
