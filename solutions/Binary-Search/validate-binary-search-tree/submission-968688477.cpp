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

    bool checkBST(TreeNode* root, long minm, long maxm){
        if(root==NULL) return true;

        if(root->val <= minm || root->val >= maxm) return false;

        return checkBST(root->left,minm,root->val) && checkBST(root->right,root->val,maxm);
    }

    bool isValidBST(TreeNode* root) {
        if(root==NULL) return true;
        long minm = LONG_MIN;
        long maxm = LONG_MAX;
        return checkBST(root,minm,maxm);
    }
};
