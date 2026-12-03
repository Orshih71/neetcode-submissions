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

/*
    1
   2 3
  4   5
 6     7
      9  8
     10 
    1
   2 3
    7 4
   8   5
        6

  
*/
class Solution {
    
    int maxDia = 0;
    public int diameterOfBinaryTree(TreeNode root) {
        dfs(root, 0);
        return maxDia;
    }

    public int dfs(TreeNode node, int height) {
        if(node == null) return height - 1;
        int left = dfs(node.left, height + 1);
        int right = dfs(node.right, height + 1);
        maxDia = Math.max(maxDia, left + right - height * 2);
        return Math.max(left, right);
    }
}
