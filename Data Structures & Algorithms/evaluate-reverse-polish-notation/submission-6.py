import operator

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ["+","-","*","/"]
        OPS = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": operator.truediv
        }

        stack = []
        for token in tokens:
            if token in operators:
                if len(stack) > 0:
                    first = int(stack.pop())
                    second = int(stack.pop())
                    res = int(OPS[token](second, first))
                    stack.append(res)
            else:
                stack.append(token)
        return int(stack[0])
