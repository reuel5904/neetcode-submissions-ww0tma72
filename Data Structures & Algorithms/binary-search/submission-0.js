class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number}
     */
    search(nums, target) {
        let left = 0;
        let right = nums.length - 1

        while (left <= right) {
            const midpoint = left + Math.floor((right - left) / 2);

            if (nums[midpoint] > target) {
                right = midpoint - 1;
            } else if (nums[midpoint] < target) {
                left = midpoint + 1;
            } else {
                return midpoint;
            }
        }
        return -1
    }
}
