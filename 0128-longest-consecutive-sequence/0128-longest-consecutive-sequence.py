class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0

        num_set = set(nums)
        longest = 0

        for n in num_set:
            if n - 1 not in num_set:
                curr = n + 1
                while curr in num_set:
                    curr += 1
                streak = curr - n
                if streak > longest:
                    longest = streak

        return longest