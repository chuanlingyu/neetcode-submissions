class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        check = {}

        for s in s1:
            check[s] = check.get(s, 0) + 1

        l = 0
        s1_length = len(s1)
        track ={}

        for r in range(len(s2)):
            track[s2[r]] = track.get(s2[r], 0) + 1

            if r - l + 1 > s1_length:
                track[s2[l]] -= 1

                if track[s2[l]] == 0:
                    del track[s2[l]]

                l += 1

            if check == track:
                return True

        return False