class Solution {
private:
    void solve(int index,vector<vector<int>> &ans,vector<int> &temp,map<int,int> &mp,vector<int> &nums){
        if(index==nums.size()){
            ans.push_back(temp);
            return;
        }

        for(int i=0;i<nums.size();i++){
            if(!mp[i]){
                // take
                temp.push_back(nums[i]);
                mp[i]=1;
                solve(index+1,ans,temp,mp,nums);

                // not take
                temp.pop_back();
                mp[i]=0;
            }
        }
    }
public:
    vector<vector<int>> permute(vector<int>& nums) {
        vector<vector<int>> ans;
        vector<int> temp;
        map<int,int> mp;
        solve(0,ans,temp,mp,nums);
        return ans;
    }
};
