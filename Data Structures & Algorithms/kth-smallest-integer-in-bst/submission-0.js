/**
 * Definition for a binary tree node.
 * class TreeNode {
 *     constructor(val = 0, left = null, right = null) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */

class Solution {
    /**
     * @param {TreeNode} root
     * @param {number} k
     * @return {number}
     */
    kthSmallest(root, k) {
        const values = [];
        inOrder(root, values)

        return values[k - 1]

        function inOrder(root, values) {
            if (!root) return;
            inOrder(root.left, values)
            values.push(root.val)
            inOrder(root.right, values)
        }
    }
}
