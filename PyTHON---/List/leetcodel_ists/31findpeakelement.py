
31Find Peak Element Medium https://leetcode.com/problems/find-peak-element/
class Solution(object):
    def findPeakElement(self, nums):
        low = 0
        high = len(nums) - 1

        while low < high:
            mid = (low + high) // 2

            if nums[mid] < nums[mid + 1]:
                low = mid + 1
            else:
                high = mid

        return low      
        # its a brute force approach           
        # if len(nums)==1:
        #     return 0
        # else:
        #     for i in range(len(nums)):
        #         if nums[0] > nums[1]:
        #             return 0
        #         if nums[-1] > nums[-2]:
        #             return len(nums) - 1
        #         if nums[i]>nums[i-1] and nums[i]>nums[i+1]:
        #             return i

        