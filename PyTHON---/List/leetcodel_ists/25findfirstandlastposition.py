
25Find First and Last Position of Element in Sorted Array Medium https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/

# nums = [5,6,7,8,8,9,10]
# target = 8
# low = 0 
# high = len(nums)-1



# while low<=high:

#     mid = (low+high)//2
#     if nums[mid]== target and nums[mid-1]<target:
#         return mid
#     if nums[mid]==target:
#         first=mid
#         high = mid-1

#     elif nums[mid] < target:
#         low = mid + 1
#     else:
#         high = mid - 1
    
# while low<=high:

#     mid = (low+high)//2

#     if nums[mid]==target:
#         last =mid
#         high = mid+1
#     elif nums[mid]<target:
#         low = mid+1
#     else:
#         high = mid-1

class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        low = 0 
        high = len(nums)-1

        first = -1
        while low<=high:

            mid = (low+high)//2
           
            if nums[mid]==target:
                first=mid
                high = mid-1

            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        
        low = 0
        high = len(nums) - 1    
        last =-1
        while low<=high:

            mid = (low+high)//2

            if nums[mid]==target:
                last =mid
                low = mid+1
            elif nums[mid]<target:
                low = mid+1
            else:
                high = mid-1
        return [first,last]
        