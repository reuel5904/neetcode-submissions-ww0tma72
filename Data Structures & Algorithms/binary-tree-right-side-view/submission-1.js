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
     * @return {number[]}
     */
    rightSideView(root) {
        let queue = []
        let ans = []

        if (root) queue.push(root)

        while (queue.length > 0) {
            let rightNode = null
            for (let i = 0, len = queue.length; i < len; i++) {
                let curr = queue.shift()
                if (curr) {
                    rightNode = curr;
                    queue.push(curr.left)
                    queue.push(curr.right)
                }   
            }
            if (rightNode)
            ans.push(rightNode.val)
        }
        return ans
    }
}
