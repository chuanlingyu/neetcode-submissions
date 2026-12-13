class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest = 0
        res = 0
        track = {}
        l = 0

        for r in range(len(s)):
            r_val = s[r]
            track[r_val] = track.get(r_val, 0) + 1

            longest = max(track[r_val], longest)

            if r - l + 1 - longest > k:
                track[s[l]] -= 1
                l += 1

            res = max(res, r - l + 1)

        return res