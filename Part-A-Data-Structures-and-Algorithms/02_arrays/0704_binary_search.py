# Given an array of integers nums which is sorted in ascending order, and an integer target, write a function to search target in nums. 
# If target exists, then return its index. Otherwise, return -1.
# You must write an algorithm with O(log n) runtime complexity.

# Example 1:

# Input: nums = [-1,0,3,5,9,12], target = 9
# Output: 4
# Explanation: 9 exists in nums and its index is 4

# Example 2:

# Input: nums = [-1,0,3,5,9,12], target = 2
# Output: -1
# Explanation: 2 does not exist in nums so return -1

from typing import List

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2
            num = nums[mid]
            if num == target:
                return mid
            elif num < target:
                left = mid + 1
            else:
                right = mid - 1

        return -1

if __name__ == '__main__':
    solution = Solution()

    assert solution.search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert solution.search([-1, 0, 3, 5, 9, 12], 2) == -1
    assert solution.search([5], 5) == 0
    assert solution.search([5], 2) == -1
    assert solution.search([1, 2, 3], 1) == 0
    assert solution.search([1, 2, 3], 3) == 2
    assert solution.search([], 1) == -1

    print("All tests passed!")


# /：True Division（普通除法）
# //：Floor Division（向下取整除法）