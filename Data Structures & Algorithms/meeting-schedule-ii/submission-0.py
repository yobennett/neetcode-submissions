"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    # intervals with sweep line
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        mp = defaultdict(int)

        # increment decrement counter for start/end timestamps
        for i in intervals:
            mp[i.start] += 1
            mp[i.end] -= 1

        # track number of ongoing meetings
        prev = 0
 
        res = 0
        for i in sorted(mp.keys()):
            prev += mp[i]
            res = max(res, prev)

        # result is max number of ongoing meetings
        # Time: O(n) pass + O(n log n) sort = O(n log n)
        # Space: O(n) for the intervals in a hashmap
        return res