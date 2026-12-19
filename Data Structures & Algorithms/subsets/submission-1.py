class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        total = []
        sub = []

        def dfs(i):
            if i == len(nums):
                total.append(sub.copy())
                return

            sub.append(nums[i])
            dfs(i + 1)

            sub.pop()
            dfs(i + 1)

        dfs(0)
        return total