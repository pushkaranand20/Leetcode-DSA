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
    void solve(TreeNode* root, int ele,TreeNode* &ans){
        if(root==NULL){
            ans = NULL;
            return;
        }

        if(root->val == ele){
            ans = root;
            return;
        }
        else if(root->val < ele) solve(root->right, ele,ans);
        else solve(root->left,ele,ans);
    }

    TreeNode* searchBST(TreeNode* root, int val) {
        TreeNode* ans;
        solve(root,val,ans);
        return ans;
    }
};
