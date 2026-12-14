class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        l=set()
        for n in nums:
            if n in l:
                return True
            l.add(n)
        return False
        