class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        map<int,int> mp;
        for(auto it: nums){
            if(mp.find(it)==mp.end()) mp[it] = 1;
            else mp[it]++;
        }
        priority_queue<pair<int,int>> pq;
        for(auto it:mp){
            pq.push({it.second,it.first});
        }
        vector<int> ans;
        while(k>0){
            pair<int,int> temp = pq.top();
            pq.pop();
            ans.push_back(temp.second);
            k--;
        }
        return ans;
    }
};
