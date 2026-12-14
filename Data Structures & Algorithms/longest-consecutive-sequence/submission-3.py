class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        track = set(nums)
        length = len(nums) / 2
        maxLength = 0

        for num in track:
            if num - 1 not in track:
                size = 1
                
                while num + 1 in track:
                    size += 1
                    num += 1

                # if size > length:
                #     return size

                maxLength = max(maxLength, size)

        return maxLength