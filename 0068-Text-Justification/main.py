class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        output = []
        word_index = 0
        total_words = len(words)

        while word_index < total_words:
            current_line_words = []
            current_line_length = len(words[word_index])
            current_line_words.append(words[word_index])
            word_index += 1

            while word_index < total_words and current_line_length + 1 + len(words[word_index]) <= maxWidth:
                current_line_length += 1 + len(words[word_index])
                current_line_words.append(words[word_index])
                word_index += 1

            if word_index == total_words or len(current_line_words) == 1:
                left_justified = ' '.join(current_line_words)
                right_padding = ' ' * (maxWidth - len(left_justified))
                output.append(left_justified + right_padding)
                continue

            total_spaces = maxWidth - (current_line_length - len(current_line_words) + 1)

            gaps_between_words = len(current_line_words) - 1
            base_spaces_per_gap, extra_spaces = divmod(total_spaces, gaps_between_words)

            justified_line = []
            for word_position, word in enumerate(current_line_words[:-1]):
                justified_line.append(word)
                spaces_to_add = base_spaces_per_gap + (1 if word_position < extra_spaces else 0)
                justified_line.append(' ' * spaces_to_add)

            justified_line.append(current_line_words[-1])
            output.append(''.join(justified_line))

        return output

if __name__ == '__main__':
    solution = Solution()
    result = solution.fullJustify(words = ["This", "is", "an", "example", "of", "text", "justification."], maxWidth = 16)
    print(result)