class Solution:
    def isValid(self, s: str) -> bool:
        map = {
            "}": "{",
            "]": "[",
            ")":  "("
        }
        stack = []
        for c in s:
            closeCh = map.get(c, None)
            if closeCh is None:
                stack.append(c)
            else:
                if len(stack) > 0:
                    top = stack[len(stack)-1]
                    if closeCh == top:
                        stack.pop()
                    else:
                        stack.append(c)
                else:
                    stack.append(c)
        return len(stack) == 0
        