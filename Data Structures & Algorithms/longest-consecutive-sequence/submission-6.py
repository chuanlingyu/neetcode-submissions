class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        track = set()

        for n in nums:
            track.add(n)

        longest = 0

        for n in track:
            if n - 1 not in track:
                cur = 1

                while n + 1 in track:
                    cur += 1
                    n += 1

                longest = max(longest, cur)

        return longest