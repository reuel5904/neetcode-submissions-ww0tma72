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
     * @return {number[][]}
     */
    levelOrder(root) {
        let queue = []
        let result = []

        if (root) queue.push(root)

        while (queue.length > 0) {
            const values = [];

            for (let i = 0, len = queue.length; i < len; i++) {
                let curr = queue.shift();
                values.push(curr.val)
                if (curr.left) queue.push(curr.left)
                if (curr.right) queue.push(curr.right)
            }

            result.push(values)
        }

        return result
    }
}
