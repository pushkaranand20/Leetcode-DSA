class Solution {
private:
    void solve(vector<int> &nums,vector<vector<int>> &ans,vector<int> &temp, int index){
        if(index==nums.size()){
            ans.push_back(temp);
            return;
        }
        // take
        temp.push_back(nums[index]);
        solve(nums,ans,temp,index+1);

        // not take
        temp.pop_back();
        solve(nums,ans,temp,index+1);
    }
public:
    vector<vector<int>> subsets(vector<int>& nums) {
        vector<vector<int>> ans;
        vector<int> temp;
        solve(nums,ans,temp,0);
        return ans;
    }
};
