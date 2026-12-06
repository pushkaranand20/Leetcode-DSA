class Solution {
public:
    int closestTarget(vector<string>& words, string target, int startIndex) {
        int minm = INT_MAX;
        int size = words.size();
        int cnt = 0;
        int pos = startIndex;
        while(cnt < size){
            if(words[pos]==target) {
                minm = min(minm, cnt);
                break;
            }
            pos = (pos+1)%size;
            cnt++;
        }

        pos = startIndex;
        cnt = 0;
        while(cnt < size){
            cout<<pos<<" ";
            if(words[pos]==target) {
                cout<<pos<<" ";
                minm = min(minm, cnt);
                break;
            }
            pos = (pos-1+size)%size;
            cnt++;;
        }

        return minm != INT_MAX ? minm : -1;
    }
};
