class Solution:
    def maxArea(self, heights: List[int]) -> int:
        L = 0
        R = len(heights) - 1
        maxArea = 0

        while L < R: 
            distance = R - L
            height = min(heights[L], heights[R])
            area = height * distance
            if area > maxArea:
                maxArea = area
            if heights[L] < heights[R]:
                L += 1
            else:
                R -= 1



        return maxArea

        
        