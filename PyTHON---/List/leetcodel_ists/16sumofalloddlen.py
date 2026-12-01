
# 16Sum of All Odd Length Subarrays Easy https://leetcode.com/problems/sum-of-all-odd-length-subarrays/

class Solution(object):
    def sumOddLengthSubarrays(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        total = 0
        for i in range(0,len(arr),2):
            
            for j in range(len(arr)-i):
                k=i+j
                total += sum(arr[j:k+1])
        return total
               
        return total