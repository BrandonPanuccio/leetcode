class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        toggle_map = [0] * 101

        for bulb in bulbs:
            toggle_map[bulb] ^= 1
        
        output = [light for light in range(len(toggle_map)) if toggle_map[light] == 1]
        return output

if __name__ == '__main__':
    solution = Solution()
    assert solution.toggleLightBulbs(bulbs = [10,30,20,10]) == [20, 30]
    print("passed")