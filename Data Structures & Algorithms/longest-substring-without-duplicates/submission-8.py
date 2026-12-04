class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        track = {}
        l = 0
        res = 0

        for i in range(len(s)):
            val = s[i]

            if val in track:
                l = max(track[val] + 1, l)

            track[val] = i

            res = max(res, i - l + 1)

        return res