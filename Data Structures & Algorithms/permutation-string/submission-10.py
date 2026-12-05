class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_check = {}

        for s in s1:
            s1_check[s] = s1_check.get(s, 0) + 1

        track = {}
        l = 0

        for r in range(len(s2)):
            val = s2[r]

            track[val] = track.get(val, 0) + 1

            if r - l + 1 > len(s1):
                left_val = s2[l]
                track[left_val] -= 1

                if track[left_val] == 0:
                    del track[left_val]

                l += 1

            if s1_check == track:
                return True

        return False