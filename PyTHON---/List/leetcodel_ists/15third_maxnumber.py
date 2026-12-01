
15Third Maximum Number Easy https://leetcode.com/problems/third-maximum-number/
class Solution(object):
    def thirdMax(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        num = set(nums)
        if len(num) > 2:
            num.remove(max(num))
            num.remove(max(num))
            return max(num)
        else:
            return max(num)
        
        