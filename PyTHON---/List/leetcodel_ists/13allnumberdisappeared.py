
13Find All Numbers Disappeared in an Array Easy https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/
class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        res = []
        n = len(nums)
        l1 = set(nums)
        for i in range(1,n+1):
            if i not in l1:
               res.append(i)
        return res
        