class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0
        s1_length = len(s1)
        track = {}
        s1_track = {}

        for s in s1:
            s1_track[s] = s1_track.get(s, 0) + 1

        for r in range(len(s2)):
            track[s2[r]] = track.get(s2[r], 0) + 1

            if r - l + 1 > s1_length:
                track[s2[l]] -= 1

                if track[s2[l]] == 0:
                    del track[s2[l]]
                    
                l += 1

            if track == s1_track:
                return True

        return False