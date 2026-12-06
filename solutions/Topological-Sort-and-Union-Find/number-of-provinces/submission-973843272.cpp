class Solution {
public:

    void dfs(int start, vector<int> &vis, vector<int> adj[]){
        vis[start] = 1;
        for(auto it: adj[start]){
            if(!vis[it]){
                dfs(it,vis,adj);
            }
        }
    }

    int findCircleNum(vector<vector<int>>& isConnected) {
        int n = isConnected.size();
        vector<int> adjList[n];
        for(int i=0;i<n;i++){
            for(int j=0;j<n;j++){
                if(isConnected[i][j]==1){
                    adjList[i].push_back(j);
                    adjList[j].push_back(i);
                }
            }
        }

        vector<int> vis(n,0);
        int ans = 0;
        for(int i=0;i<n;i++){
            if(!vis[i]){
                dfs(i,vis,adjList);
                ans++;
            }
        }

        return ans;
    }
};
