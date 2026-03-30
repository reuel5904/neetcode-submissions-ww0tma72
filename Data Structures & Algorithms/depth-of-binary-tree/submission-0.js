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
     * @return {number}
     */
    maxDepth(root) {
        let queue = []
        let level = 0

        if (root) queue.push(root)

        while (queue.length > 0) {
            for (let i = 0, len = queue.length; i < len; i++) {
                let curr = queue.shift()
                if (curr.left) queue.push(curr.left)
                if (curr.right) queue.push(curr.right)
            }
            level++
        }

        return level
    }
}
