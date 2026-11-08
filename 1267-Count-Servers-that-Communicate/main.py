class Solution:
    def countServers(self, grid: list[list[int]]) -> int:

        communicating_servers = 0
        column_servers = [0] * len(grid[0])
        row_servers = []

        for row in grid:
            row_servers.append(sum(row))
            for i, server in enumerate(row):
                column_servers[i] += server

        for i, row in enumerate(grid):
            for j, server in enumerate(row):
                if server:
                    if (row_servers[i] > 1 or column_servers[j] > 1):
                        communicating_servers += 1
        
        return communicating_servers


if __name__ == '__main__':
    solution = Solution()
    result = solution.countServers(grid = [[1,0],[1,1]])
    print(result)