/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */

class Solution {

    private boolean res = true;

    public boolean isBalanced(TreeNode root) {
        getHeight(root);
        return res;
    }   

    private int getHeight(TreeNode node) {
        if(node == null) return 0;
        int left = getHeight(node.left);
        int right = getHeight(node.right);
        if(Math.abs(left - right) > 1) res = false;
        return 1 + Math.max(left, right);
    }
}
