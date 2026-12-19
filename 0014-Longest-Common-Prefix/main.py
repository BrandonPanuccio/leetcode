class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        first = min(strs)
        last = max(strs)

        min_length = min(len(first), len(last))
        i = 0
        while i < min_length and first[i] == last[i]:
            i += 1

        return first[:i]

if __name__ == '__main__':
    solution = Solution()

    assert solution.longestCommonPrefix(["flower","flow","flight"]) == "fl"
    assert solution.longestCommonPrefix(["dog","racecar","car"]) == ""
    print("passed")