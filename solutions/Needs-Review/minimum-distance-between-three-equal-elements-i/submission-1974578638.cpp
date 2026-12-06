class Solution {
public:
    int minimumDistance(vector<int>& nums) {
        map<int,vector<int>> mp;
        if(nums.size()<3) return -1;

        for(int i=0;i<nums.size();i++){
            mp[nums[i]].push_back(i);
        }
        


        int min_distance = INT_MAX;
        for(auto it: mp){
            vector<int> indexes = it.second;
            if(indexes.size()>2){
                int l=0, r=2;
                while(r<indexes.size()){
                    min_distance = min(min_distance,2*(indexes[r]-indexes[l]));
                    l++, r++;
                }
            }
        }

        return min_distance == INT_MAX ? -1 : min_distance;
    }
};
