from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # if len(s) != len(t):
        #     return False

        # s_chars = Counter(s)
        # t_chars = Counter(t)

        # for char in s_chars:
        #     if s_chars[char] != t_chars[char]:
        #         return False

        # return True
        if len(s) != len(t):
            return False

        return Counter(s) == Counter(t)

if __name__ == "__main__":
    solution = Solution()

    assert solution.isAnagram("anagram", "nagaram") == True
    assert solution.isAnagram("rat", "car") == False

    print("passed")