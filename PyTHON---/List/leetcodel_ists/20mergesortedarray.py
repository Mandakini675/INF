
20Merge Sorted Array Easy https://leetcode.com/problems/merge-sorted-array/
class Solution(object):
    def merge(self, nums1, m, nums2, n):
        """
        :type nums1: List[int]
        :type m: int
        :type nums2: List[int]
        :type n: int
        :rtype: None Do not return anything, modify nums1 in-place instead.
        """
        j=0
        for i in range(m,m+n):
            nums1[i]=nums2[j]
            j+=1
            
        nums1.sort()
        return nums1

# ------------------->

class Solution(object):
    def merge(self, nums1, m, nums2, n):
        """
        :type nums1: List[int]
        :type m: int
        :type nums2: List[int]
        :type n: int
        :rtype: None Do not return anything, modify nums1 in-place instead.
        """
        
        k = m+n-1
        n1 = m-1
        n2 = n-1
        while n1>=0 and n2>=0:
            # it is because if any one have no value left but another arr does contain so  we are using another while to process left elements
            
            if nums1[n1] > nums2[n2]:

                nums1[k] = nums1[n1]
                n1-=1
            else:
                nums1[k] = nums2[n2]
                n2-=1
            k-=1

        while n2 >= 0:
            nums1[k] = nums2[n2]
            k -= 1
            n2 -= 1