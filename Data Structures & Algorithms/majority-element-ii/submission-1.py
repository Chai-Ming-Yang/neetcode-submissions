class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        freq = defaultdict(int)
        threshold = len(nums) // 3
        res = set()
        for n in nums:
            freq[n] += 1
            if freq[n] > threshold:
                res.add(n)
        return list(res)