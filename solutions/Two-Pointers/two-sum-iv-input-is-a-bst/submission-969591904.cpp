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

    void inorder_traversal(TreeNode* root, vector<int> &ans){
        if(root==NULL) return;

        inorder_traversal(root->left,ans);
        ans.push_back(root->val);
        inorder_traversal(root->right,ans);
    }

    bool findTarget(TreeNode* root, int k) {
        vector<int> inorder;
        inorder_traversal(root,inorder);
        int start = 0, end = inorder.size()-1;
        while(start<end){
            if(inorder[start]+inorder[end]==k) return true;
            else if(inorder[start]+inorder[end] > k) end--;
            else start++;
        }

        return false;
    }
};
