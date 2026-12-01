
19Missing Number Easy https://leetcode.com/problems/missing-number/
class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        s = set(nums)
        n = len(nums)
        for i in range(n+1):
            if i not in s:
                return i 