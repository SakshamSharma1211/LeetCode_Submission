class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        a = []
        best = 0

        for ch in s:
            if ch in a:
                # Drop everything up to and including the previous ch
                idx = a.index(ch)
                a = a[idx + 1:]
            a.append(ch)
            best = max(best, len(a))

        return best