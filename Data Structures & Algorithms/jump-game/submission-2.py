class Solution:
    def canJump(self, nums: List[int]) -> bool:
        further = 0

        for i in range(len(nums)):
            if further < i:
                return False

            further = max(i + nums[i], further)

            if further >= len(nums) - 1:
                return True

        return False