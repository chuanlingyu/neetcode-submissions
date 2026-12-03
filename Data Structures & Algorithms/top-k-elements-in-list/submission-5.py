class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        track = {}
        for num in nums:
            track[num] = track.get(num, 0) + 1

        res = [[] for _ in range(len(nums) + 1)]

        for key, values in track.items():
            res[values].append(key)

        output = []

        for i in range(len(res) - 1, -1, -1):
            for num in res[i]:
                output.append(num)

                if len(output) == k:
                    return output


        return output