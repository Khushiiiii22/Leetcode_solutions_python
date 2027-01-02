class Solution:
    def secondHighest(self, s: str) -> int:
        digits = set()

        for ch in s:
            if ch.isdigit():
                digits.add(int(ch))

        nums = sorted(digits, reverse=True)

        return nums[1] if len(nums) >= 2 else -1
        