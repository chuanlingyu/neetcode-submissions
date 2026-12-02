class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [1] * n
        suffix = [1] * n
        output = [1] * n

        for i in range(1, n):
            prefix[i] = prefix[i - 1] * nums[i - 1]
            j = n - 1 - i

            suffix[j] = suffix[j + 1] * nums[j + 1]

        for i in range(n):
            output[i] = prefix[i] * suffix[i]

        return output