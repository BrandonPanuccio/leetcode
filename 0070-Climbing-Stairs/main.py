class Solution:
    def climbStairs(self, n: int) -> int:

        memo = {1:1, 2:2}

        def solve(i):

            if i in memo:
                return memo[i]

            memo[i] = solve(i-1) + solve(i-2)

            return memo[i]

        return solve(n)

        # if n <= 2:
        #     return n

        # dp = [0] * (n+1)

        # dp[1]=1
        # dp[2]=2

        # for i in range(3, n+1):
        #     dp[i] = dp[i-1] + dp[i-2]

        # return dp[n]

if __name__ == '__main__':
    solution = Solution()
    assert solution.climbStairs(2) == 2
    assert solution.climbStairs(3) == 3
    print("passed")