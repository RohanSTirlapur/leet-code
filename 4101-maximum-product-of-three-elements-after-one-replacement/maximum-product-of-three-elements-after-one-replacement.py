
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()

        n = len(nums)

        # Maximum product using replacement
        a = 100000 * nums[-1] * nums[-2]
        b = 100000 * nums[0] * nums[1]

        c = -100000 * nums[-1] * nums[0]
        d = -100000 * nums[0] * nums[1]

        return max(a, b, c, d)
