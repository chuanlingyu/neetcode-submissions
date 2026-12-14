class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        track = set(nums)
        length = len(nums) / 2
        maxLength = 0

        for num in track:
            if num - 1 not in track:
                size = 1
                
                while num + size in track:
                    size += 1

                maxLength = max(maxLength, size)

        return maxLength