
213Sum Medium https://leetcode.com/problems/3sum/
class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        #  its a two pointer and hashing too that will cover that next time 
        
        nums.sort()
        result = []
        for i in range(len(nums)-2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left = i+1
            right = len(nums)-1
            target = - nums[i]

            
            while left < right :
                total = nums[left] + nums[right]

                if total== target:
                    result.append([nums[i],nums[left],nums[right]])
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1


                elif total < target:
                    left+=1
                else:
                    right-=1
        return result