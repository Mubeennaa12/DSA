class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]: 
            return False  # Edge case: Empty matrix
        
        rows, cols = len(matrix), len(matrix[0])
        left, right = 0, (rows * cols) - 1  # Treat as a 1D sorted array

        while left <= right:
            mid = left + (right - left) // 2
            mid_value = matrix[mid // cols][mid % cols]  # Convert 1D index to 2D indices

            if mid_value == target:
                return True
            elif mid_value < target:
                left = mid + 1
            else:
                right = mid - 1

        return False