class Solution:
    def firstUniqChar(self, s: str) -> int:

        freq = {}

        for char in s:
            freq[char] = freq.get(char,0) + 1

        for i, char in enumerate(s):
            if freq[char] == 1:
                return i

        return -1


if __name__ == "__main__":
    solution = Solution()

    assert solution.firstUniqChar("leetcode") == 0

    print("passed")