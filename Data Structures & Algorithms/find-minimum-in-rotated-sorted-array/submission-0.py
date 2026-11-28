class Solution:
    # binary search 
    def findMin(self, nums: List[int]) -> int:
        L, R = 0, len(nums) - 1

        result = nums[0]

        while L <= R:
            # sorted
            if nums[L] < nums[R]:
                result = min(result, nums[L])
                break

            # unsorted
            M = (L + R) // 2
            result = min(result, nums[M])
            if nums[M] >= nums[L]:
                L = M + 1
            else:
                R = M - 1
        
        return result