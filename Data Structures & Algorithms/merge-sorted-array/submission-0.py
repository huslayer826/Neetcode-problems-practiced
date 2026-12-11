class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        P1 = m - 1
        P2 = n - 1
        P3 = len(nums1) - 1

        while P2 >= 0:
            if P1 >= 0 and nums1[P1] > nums2[P2]:
                nums1[P3] = nums1[P1]
                P1 -= 1
                P3 -= 1
            else:
                nums1[P3] = nums2[P2]
                P3 -= 1
                P2 -= 1



        