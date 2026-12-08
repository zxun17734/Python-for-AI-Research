class Solution:
    
    # Method 1: Squaring and Sorting
    # Time Complexity: O(n log n)
    # Space Complexity: O(n)
    def sortedSquares_brute_force(self, nums: list[int]) -> list[int]:
        return sorted([num ** 2 for num in nums])

    # Method 2: Two Pointers (Optimal)
    # Time Complexity: O(n)
    # Space Complexity: O(n), including the output array
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [0] * n

        left = 0
        right = n - 1
        index = n - 1

        while left <= right:
            left_square = nums[left] ** 2
            right_square = nums[right] ** 2

            if left_square > right_square:
                result[index] = left_square
                left += 1
            else:
                result[index] = right_square
                right -= 1

            index -= 1

        return result


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([-4, -1, 0, 3, 10], [0, 1, 9, 16, 100]),
        ([-7, -3, 2, 3, 11], [4, 9, 9, 49, 121]),
        ([-5, -3, -1], [1, 9, 25]),
        ([1, 2, 3], [1, 4, 9]),
        ([-2, 0, 2], [0, 4, 4]),
        ([-5], [25]),
        ([0, 0, 0], [0, 0, 0]),
    ]

    for nums, expected in test_cases:
        assert solution.sortedSquares_brute_force(nums) == expected
        assert solution.sortedSquares(nums) == expected

    print("All tests passed for both methods!")