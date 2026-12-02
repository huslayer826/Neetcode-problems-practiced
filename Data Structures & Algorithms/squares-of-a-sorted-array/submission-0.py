class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        L = 0
        R = len(nums) - 1
        A = []
        while L <= R:
            if abs(nums[L]) > abs(nums[R]):
                A.append(nums[L] ** 2)
                L += 1

            else:
                A.append(nums[R] ** 2)
                R -= 1
        A.reverse()
        return A
