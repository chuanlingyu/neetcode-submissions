class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)

        for n in nums:
            freq[n] += 1

        track = [[] for _ in range(len(nums) + 1)]

        for key, val in freq.items():
            track[val].append(key)

        res = []

        for i in range(len(track) - 1, -1, -1):
            for n in track[i]:
                res.append(n)

                if len(res) == k:
                    return res


        return res