class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        output = []
        total = 0
        for i, num in enumerate(reversed(digits)):
            total += (num*(10**i))
        total += 1

        for i in str(total):
            output.append(int(i))
        
        return output

if __name__ == '__main__':
    solution = Solution()
    result = solution.plusOne(digits = [9])
    print(result)