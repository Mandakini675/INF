# 12Maximum Subarray Easy https://leetcode.com/problems/maximum-subarray/
class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        maxm = float('-inf')
        currsum = 0

        for i in nums:
            currsum+=i
            if currsum>maxm:
                maxm = currsum 
            if currsum <0:
                currsum = 0
        return maxm