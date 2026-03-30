class Solution {
    /**
     * @param {number[]} numbers
     * @param {number} target
     * @return {number[]}
     */
    twoSum(nums, target) {
        let [left, right] = [0, nums.length - 1]

        while (left < right) {
            /* 
            [ 2, 3, 4 ] = target 6
              L.    R 
            */
            let sum = nums[right] + nums[left]

            if (sum > target) {
                right--
            } else if (sum < target) {
                left++
            } else {
                return [left + 1, right + 1]
            }
        }
    }
}
