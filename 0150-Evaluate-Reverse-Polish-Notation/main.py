import math

class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        
        if len(tokens) == 1:
            return int(tokens[0])

        stack = []

        for token in tokens:
            if token == "+":
                b = stack.pop()
                a = stack.pop()
                stack.append(int(a)+int(b))
            elif token == "-":
                b = stack.pop()
                a = stack.pop()
                stack.append(int(a)-int(b))
            elif token == "*":
                b = stack.pop()
                a = stack.pop()
                stack.append(int(a)*int(b))
            elif token == "/":
                b = stack.pop()
                a = stack.pop()
                stack.append(math.trunc(int(a)/int(b)))
            else:
                stack.append(token)
            
        return stack[0]

if __name__ == '__main__':
    solution = Solution()
    assert solution.evalRPN(tokens = ["2","1","+","3","*"]) == 9
    print("passed")