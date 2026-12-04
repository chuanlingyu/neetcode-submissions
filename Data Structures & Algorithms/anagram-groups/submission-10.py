class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}

        for s in strs:
            val = ''.join(sorted(s))

            res.setdefault(val, []).append(s)

        return list(res.values())