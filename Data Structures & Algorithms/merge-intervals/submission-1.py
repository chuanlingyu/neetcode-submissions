class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])

        output = []

        for a, b in intervals:
            if not output or output[-1][1] < a:
                output.append([a, b])

            else:
                output[-1][1] = max(output[-1][1], b)


        return output