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

    bool check(TreeNode* ltree, TreeNode* rtree){
        if(ltree==NULL && rtree==NULL) return true;
        else if(ltree==NULL || rtree==NULL) return false;

        if(ltree->val != rtree->val) return false;

        return check(ltree->right,rtree->left) && check(ltree->left,rtree->right);
    }
    
    bool isSymmetric(TreeNode* root) {
        if(root==NULL) return true;

        return check(root->left,root->right);
    }
};
