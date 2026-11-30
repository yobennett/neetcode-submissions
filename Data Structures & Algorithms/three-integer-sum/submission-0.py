class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort() # O(n * log n)

        result = []

        # fix i
        # O(n ^ 2)
        for i in range(len(nums)):

            # early exit since no negative nums to the right since
            # nums is sorted in ascending order
            if nums[i] > 0:
                break

            # skip duplicates
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # two pointers
            target = -nums[i]
            L, R = i + 1, len(nums) - 1

            while L < R:

                # equal, match
                if nums[L] + nums[R] == target:
                    result.append([nums[i], nums[L], nums[R]])
                    L += 1
                    R -= 1

                    # skip to different value
                    while L < R and nums[L] == nums[L - 1]:
                        L += 1


                # too small
                elif nums[L] + nums[R] < target:
                    L += 1

                # too large
                else:
                    R -= 1

        # Time: O(n ^ 2)
        #   where n is the number of input nums
        #   `sort()` is O(n * log n) but dominated by O(n^2) loop
        # Space O(n)
        #   `sort()` uses buffer n / 2, otherwise O(1)
        return result