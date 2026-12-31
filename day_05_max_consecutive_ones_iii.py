"""
Day 05: Max Consecutive Ones III

LeetCode: https://leetcode.com/problems/max-consecutive-ones-iii/

Problem: Given a binary array nums and integer k, flip at most k zeros.
Return the longest run of consecutive ones possible.

Approach: Sliding window holding at most k zeros.

Time: O(n)
Space: O(1)
"""


class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0
        zeros = 0
        best = 0

        for right, num in enumerate(nums):
            if num == 0:
                zeros += 1

            # too many zeros: move left until one leaves the window
            while zeros > k:
                if nums[left] == 0:
                    zeros -= 1
                left += 1

            best = max(best, right - left + 1)

        return best