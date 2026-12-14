class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum = 0
        track = defaultdict(int)
        track[0] = 1
        res = 0

        for num in nums:
            prefix_sum += num
            res += track[prefix_sum - k]
            track[prefix_sum] += 1

        return res