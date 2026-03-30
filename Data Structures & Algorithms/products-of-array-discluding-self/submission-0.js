class Solution {
    /**
     * @param {number[]} nums
     * @return {number[]}
     */
    productExceptSelf(nums) {
        let output = []
        let prefix = 1
        let postfix = 1

        for (let i = 0; i < nums.length; i++) {
            output[i] = prefix;
            prefix *= nums[i]
        }

        console.log(output)

        for (let i = nums.length - 2; i >= 0 ; i--) {
            postfix *= nums[i + 1]
            output[i] *= postfix
        }
        /*
        [6, 24, 48, 48]
        [1, 2, 4, 6]
        */
        return output
    }
}
