"""
Day 04: Longest Repeating Character Replacement (LeetCode 424)

Problem: Given uppercase string s and integer k, change at most k characters.
Return the length of the longest substring of one repeated letter.

Approach: Sliding window + frequency map.
A window is valid if (window length - highest letter count) <= k.
max_freq is never decreased, because only a higher count can improve the answer.

Time: O(n)
Space: O(1), at most 26 counts
"""


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        max_freq = 0  # best single-letter count seen in any window
        best = 0

        for right, ch in enumerate(s):
            count[ch] = count.get(ch, 0) + 1
            max_freq = max(max_freq, count[ch])

            # too many letters to change: shrink from the left
            while (right - left + 1) - max_freq > k:
                count[s[left]] -= 1
                left += 1

            best = max(best, right - left + 1)

        return best
