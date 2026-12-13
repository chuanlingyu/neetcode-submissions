class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        track = set(nums)
        res = 0

        for num in track:
            if num - 1 not in track:
                size = 1

                while num + 1 in track:
                    num += 1

                    size += 1

                res = max(res, size)

        return res