class Solution {
    /**
     * @param {number[]} heights
     * @return {number}
     */
    maxArea(heights) {
        let result = 0

        /*
        heights represent height of container
        compare distance of two elements, plus maximum height compatibility
        return max result of that

        1. loop through heights array, set two pointers L and R
        2. determine distance between the two pointers, (R - L)
        3. determine height equality between two pointers (Math.min(height[r], height[l]))
        4. multiply both height and distance
        5. result = math.max that multiply
        */

        let left = 0;
        let right = heights.length - 1;

        while (left < right) {
            const distance = right - left;
            const height = Math.min(heights[left], heights[right])

            const waterAmount = distance * height;
            result = Math.max(result, waterAmount)

            console.log(distance, height, waterAmount, result, heights[left], heights[right])

            if (heights[left] < heights[right]) {
                left++
            } else if (heights[right] < heights[left]) {
                right--
            } else if (heights[left] == heights[right]) {
                left++
                right--
            }

        }
        /*
        1, 6 = 
        */

        return result
    }
}
