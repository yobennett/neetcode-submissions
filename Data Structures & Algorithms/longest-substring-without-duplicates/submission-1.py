class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        currLength, maxLength = 0, 0
        L = 0
        seen = {} # last index where each character appeared

        # advance R
        for R in range(len(s)):
            # repeat character if seen
            if s[R] in seen:
                # shrink the window to remove the duplicate, jump L
                # KEY = earliest starting point is last index where s[R] appeared or L
                L = max(seen[s[R]] + 1, L)

            # set curr index to last index where s[R] appeared
            seen[s[R]] = R 

            # update to longest length
            maxLength = max(maxLength, R - L + 1)

        return maxLength