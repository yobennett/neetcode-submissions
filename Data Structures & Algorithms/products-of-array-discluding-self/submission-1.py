class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [1] * n

        # prefix
        # running product from left to right
        # empty product is 1
        prefix = 1
        for i in range(n):
            result[i] = prefix
            prefix *= nums[i]

        # suffix
        # running product from right to left
        # empty product is 1
        suffix = 1
        for i in range(n - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]

        return result