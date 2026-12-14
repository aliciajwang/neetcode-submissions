class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        left = 0
        longest = 0
        seen = {}
        i = 0

        while i < len(s):
            if s[i] in seen:
                left = max(left, seen[s[i]] + 1)

            longest = max(longest, i - left + 1)
            seen[s[i]] = i
            i+=1

        return longest

        