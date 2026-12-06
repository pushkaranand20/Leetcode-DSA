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
    int findHeight(TreeNode* root){
        if(root==NULL) return 0;
        int lh = findHeight(root->left);
        int rh = findHeight(root->right);

        return 1+max(lh,rh);
    }

    void solve(TreeNode* root, int &maxDia){
        if(root==NULL) return;
        int lh = findHeight(root->left);
        int rh  =findHeight(root->right);

        maxDia = max(maxDia,lh+rh);

        solve(root->left,maxDia);
        solve(root->right,maxDia);

    }

    int diameterOfBinaryTree(TreeNode* root) {
        int maxDia = 0;
        solve(root,maxDia);
        return maxDia;
    }
};
