class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        exists = set(nums)
        res = 0
        for i in exists:
            if i - 1 in exists:
                continue
            length = 1
            while i + length in exists:
                length += 1
            res = max(res, length)
        return res