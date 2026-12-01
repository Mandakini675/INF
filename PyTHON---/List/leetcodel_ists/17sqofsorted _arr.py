
17Squares of a Sorted Array Easy https://leetcode.com/problems/squares-of-a-sorted-array/
class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        # """
        # one way but its O(nlog n)
        # for i in range(len(nums)):
        #     sq = nums[i]*nums[i]
        #     nums[i] = sq
        # return sorted(nums)
        
        # and it is O(n)
        left = 0
        right = len(nums) - 1
        result = [0] * len(nums)
        position = len(nums) - 1

        while left <= right:
            if abs(nums[left]) > abs(nums[right]):
                result[position] = nums[left] ** 2
                left += 1
            else:
                result[position] = nums[right] ** 2
                right -= 1

            position -= 1

        return result



# At every step:
# 1. Compare abs(nums[left]) and abs(nums[right]).
# 2. Square the larger one.
# 3. Place it at result[position].
# 4. Move the corresponding pointer inward.
# 5. Decrease position.