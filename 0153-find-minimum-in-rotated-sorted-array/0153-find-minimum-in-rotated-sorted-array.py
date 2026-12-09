class Solution:
    def findMin(self, nums: list[int]) -> int:
        start, end = 0, len(nums) - 1

        while start < end:
            mid = (start + end) // 2

            # If mid element is greater than the last element,
            # the minimum is in the right half.
            if nums[mid] > nums[end]:
                start = mid + 1
            else:
                # Otherwise, the minimum is in the left half or could be mid.
                end = mid

        # When start == end, start points to the minimum element.
        return nums[start]
