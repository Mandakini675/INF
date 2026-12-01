
27Merge Intervals Medium https://leetcode.com/problems/merge-intervals/
class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals.sort(key=lambda x: x[0])

        result = []

        for interval in intervals:
            if not result or interval[0] > result[-1][1]:
                result.append(interval)
            else:
                result[-1][1] = max(result[-1][1], interval[1])

        return result

# 1. Sort all intervals based on their starting value.
# 2. Create an empty result list.
# 3. Traverse each interval:
#    a. If result is empty OR
#       current interval's start > last interval's end:
#           Add the current interval to result.
#    b. Otherwise:
#           The intervals overlap.
#           Merge them by updating the last interval's end
#           to the maximum of both ending values.
# 4. Return result.