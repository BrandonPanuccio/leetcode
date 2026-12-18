class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        output = 0

        for num1 in arr1:
            for num2 in arr2:
                if abs(num1 - num2) <= d:
                    break
            else:
                output += 1

        return output

if __name__ == '__main__':
    solution = Solution()
    result = solution.findTheDistanceValue(arr1 = [4,5,8], arr2 = [10,9,1,8], d = 2)
    print(result)