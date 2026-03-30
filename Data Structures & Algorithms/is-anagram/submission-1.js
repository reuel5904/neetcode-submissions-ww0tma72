class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {
        if (s.length !== t.length) return false;

        let hashMap = new Map();

        for (let i = 0; i < s.length; i++) {
            hashMap.set(s[i], hashMap.has(s[i]) ? hashMap.get(s[i]) + 1 : 1)
        }

        for (let i = 0; i < t.length; i++) {
            if (hashMap.has(t[i])) {
                hashMap.set(t[i], hashMap.get(t[i]) - 1)
            } else {
                return false;
            }
        }

        // console.log(hashMap)
        return [...hashMap.values()].every(value => value == 0)
    }
}
