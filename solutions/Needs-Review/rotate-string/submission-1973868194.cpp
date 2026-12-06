class Solution {
public:
    bool rotateString(string s, string goal) {
        // brute force 
        // do rotation character by character for the str and mathc with goal

        //optimised
        if(goal.size() != s.size()) return false;
        string res = s + s;
        int flag = res.find(goal);
        if(flag != string::npos) return true;
        return false;
    }
};
