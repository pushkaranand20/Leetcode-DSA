class Solution {
public:
    int numIdenticalPairs(vector<int>& nums) {
       
        vector<int> v(nums.size(), 0);
        int ans=0;
        for(int i=0; i<nums.size(); i++){
             int cnt=1;
            
            for(int j=i+1; j<nums.size(); j++){
                if(v[j]==0){
                    if(nums[i]==nums[j]){
                        cnt++;
                        v[j]+=1;
                    }
                }
            }
            if(cnt>1){
                    ans = ans +(cnt*(cnt-1))/2;
            }
        }
        return ans;
        
    }
};
