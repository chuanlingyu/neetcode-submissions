class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()

        res = 0
        prev = intervals[0][1]

        for a, b in intervals[1:]:
            if a < prev:
                prev = min(prev, b)
                res += 1

            else:
                prev = b

        return res