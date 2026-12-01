
28Minimum Size Subarray Sum Medium https://leetcode.com/problems/minimum-size-subarray-sum/

class Solution(object):
    def minSubArrayLen(self, target, nums):
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        left =0 
        windowsum = 0
        ans = float('inf')
        for right in range(len(nums)):
            windowsum += nums[right]
            while windowsum >=target:
                ans = min(ans,right-left+1)
                windowsum-=nums[left]
                left+=1
        return 0 if ans == float('inf') else ans