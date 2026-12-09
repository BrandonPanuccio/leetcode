class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = (n*(n+1))//2
        return total_sum - sum(nums)

solution = Solution()
result = solution.missingNumber(nums = [9,6,4,2,3,5,7,0,1])
print(result)