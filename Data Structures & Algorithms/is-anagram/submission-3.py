class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        track_1 = {}
        track_2 = {}

        for i in range(len(s)):
            track_1[s[i]] = track_1.get(s[i], 0) + 1
            track_2[t[i]] = track_2.get(t[i], 0) + 1

        return track_1 == track_2