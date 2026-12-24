class Solution:
    def calculate(self, s: str) -> int:

        stack = []
        number = 0
        sign = '+'

        for i, ch in enumerate(s):

            if ch.isdigit():
                number = number * 10 + int(ch)

            if ch in '+-*/' or i == len(s) - 1:

                if sign == '+':
                    stack.append(number)

                elif sign == '-':
                    stack.append(-number)

                elif sign == '*':
                    stack.append(stack.pop() * number)

                elif sign == '/':
                    stack.append(int(stack.pop() / number))

                sign = ch
                number = 0

        return sum(stack)

        