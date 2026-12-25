from itertools import combinations

class Solution:
    def flipLights(self, n: int, presses: int) -> int:

        # statuses = set()

        # for k in range(5):
        #     if k <= presses and (presses - k) % 2 == 0:

        #         for combo in combinations([1, 2, 3, 4], k):

        #             lights = [1] * n

        #             for button in combo:

        #                 if button == 1:
        #                     for i in range(n):
        #                         lights[i] ^= 1

        #                 elif button == 2:
        #                     for i in range(1, n, 2):
        #                         lights[i] ^= 1

        #                 elif button == 3:
        #                     for i in range(0, n, 2):
        #                         lights[i] ^= 1

        #                 elif button == 4:
        #                     for i in range(0, n, 3):
        #                         lights[i] ^= 1

        #             statuses.add(tuple(lights))

        # return len(statuses)

        if presses == 0:
            return 1
        if n == 1:
            return 2
        if n == 2:
            return 3 if presses == 1 else 4
        if n >= 3:
            if presses == 1:
                return 4
            elif presses == 2:
                return 7
            else:
                return 8

if __name__ == '__main__':
    solution = Solution()

    assert solution.flipLights(n = 1, presses = 1) == 2
    assert solution.flipLights(n = 2, presses = 1) == 3
    assert solution.flipLights(n = 3, presses = 1) == 4
    print("passed")
