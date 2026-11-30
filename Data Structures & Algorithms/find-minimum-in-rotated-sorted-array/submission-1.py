class Solution:
    def findMin(self, nums: List[int]) -> int:
        L, R = 0, len(nums) - 1

        # default answer to first element
        # safe because it's an actual element. The minimum can't be larger. It only gets lowered as
        # every update uses `min()` and `min()` only moves down from there.
        result = nums[0]

        while L <= R:
            # sorted
            # nums[L] can only be less than nums[R] if the range [L, R] is sorted,
            # which means there is no drop and nums[L] is the minimum of the range [L, R]
            if nums[L] < nums[R]:
                result = min(result, nums[L])
                break

            # unsorted
            M = (L + R) // 2
            # compare current result with nums[M] because next update to L and R pointers exclude M from the range
            result = min(result, nums[M])
            # <= instead of < because when it's possible for M == L (ex. two elements) it falls into the `else` branch
            # incorrectly identifying M as in the low run, moving the R pointer, and prematurely exiting the loop
            if nums[L] <= nums[M]:
                # search right half
                # [L, M] range is in sorted order since nums[L] <= nums[M]
                # and the entire segment is in the high run.
                # L is in the high run since we know the [L, R] range is not sorted otherwise we would've broken out
                # of the loop earlier with the `nums[L] < nums[R]` check.
                # If the drop was in the [L, M] range then nums[L] > nums[M].
                # Since that's not the case, the drop is in the right half.
                L = M + 1
            else:
                # search left half
                # M is in the low run
                # the minimum is at M or to the left
                # everything right of M is also in the low run, which is ascending, so it's all larger than nums[M].
                R = M - 1

        # Time: O(log n)
        # Space: O(1)
        return result