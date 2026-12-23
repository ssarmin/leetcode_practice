class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        right = 0
        sum = 0
        min_len = sys.maxsize
        while right < len(nums):
            sum = sum + nums[right]
            right = right + 1
            while left < right and sum >= target:
                sum = sum - nums[left]
                min_len = min(min_len, right - left)
                left = left + 1
        if min_len == sys.maxsize:
            return 0
        return min_len


# 20
# [2,16,14,15]
# 11
# [1,2,3,4,5]
# 7
# [2,2,3,4,3]
# 15
# [1,2,3,4,5]
# 213
# [12,28,83,4,25,26,25,2,25,25,25,12]
# 80
# [10,5,13,4,8,4,5,11,14,9,16,10,20,8]
# 6
# [10,2,3]
