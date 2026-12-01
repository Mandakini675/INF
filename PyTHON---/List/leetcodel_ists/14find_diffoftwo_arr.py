
14Find the Difference of Two Arrays Easy https://leetcode.com/problems/find-the-difference-of-two-arrays/

class Solution(object):
    def findDifference(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[List[int]]
        """
        
        a1 = set(nums1)-set(nums2)
        a2  = set(nums2)-set(nums1)
        
        return [list(a1),list(a2)]