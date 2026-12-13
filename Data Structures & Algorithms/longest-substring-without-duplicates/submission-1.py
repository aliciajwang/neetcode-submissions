class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        hashmap = {}
        left = 0
        longest = 0
        for x in range(len(s)):
            if s[x] in hashmap:
                left = max(left, hashmap[s[x]] + 1)
            
            hashmap[s[x]] = x
            longest = max(longest, x - left + 1)
        return longest

        