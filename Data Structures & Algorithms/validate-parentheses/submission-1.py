class Solution:
    def isValid(self, s: str) -> bool:
        hm = {')': '(', ']': '[', '}':'{'}
        stack = []
        for i in s:
            if i == '(' or i == '{' or i == '[':
                stack.append(i)
            elif len(stack) == 0:
                return False
            elif stack.pop() == hm[i]:
                continue
            else:
                return False
        return len(stack) == 0