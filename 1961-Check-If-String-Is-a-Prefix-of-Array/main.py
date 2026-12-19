class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:

        word_match = ""
        prev_len = 0

        for word in words:
            if word != s[prev_len:(len(word)+prev_len)]:
                return False
            prev_len += len(word)
            word_match += word

            if s == word_match:
                return True


if __name__ == "__main__":
    solution = Solution()

    assert solution.isPrefixString("iloveleetcode", ["i","love","leetcode","apples"]) == True
    assert solution.isPrefixString("iloveleetcode", ["apples","i","love","leetcode"]) == False
    print("passed")