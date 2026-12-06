/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:

    void solve(TreeNode* root, int level, map<int,int> &mpp){
        if(root==NULL) return;

        if(mpp.find(level)==mpp.end()) mpp[level] = root->val;

        solve(root->right,level+1,mpp);
        solve(root->left,level+1,mpp);
    }

    vector<int> rightSideView(TreeNode* root) {
        vector<int> ans;
        if(root==NULL) return ans;

        map<int,int> mpp;
        solve(root,0,mpp);
        for(auto it: mpp) ans.push_back(it.second);
        return ans;
    }
};
