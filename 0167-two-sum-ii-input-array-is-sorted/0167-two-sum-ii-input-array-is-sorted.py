class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        l, r = 0, len(numbers) - 1
        while (s := numbers[l] + numbers[r]) != target:
            l, r = (l + 1, r) if s < target else (l, r - 1)
        return [l + 1, r + 1]