"""
Day 06: Minimum Size Subarray Sum

LeetCode: https://leetcode.com/problems/minimum-size-subarray-sum/

Problem: Given positive integers nums and a target, return the length of the
shortest contiguous subarray with sum >= target, or 0 if there is none.

Approach: Sliding window. Grow on the right until the sum is big enough,
then shrink from the left while it stays big enough.

Time: O(n)
Space: O(1)
"""


class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        total = 0
        best = float("inf")  # no valid window found yet

        for right, num in enumerate(nums):
            total += num

            # window is valid: record it, then try a shorter one
            while total >= target:
                best = min(best, right - left + 1)
                total -= nums[left]
                left += 1

        return 0 if best == float("inf") else best