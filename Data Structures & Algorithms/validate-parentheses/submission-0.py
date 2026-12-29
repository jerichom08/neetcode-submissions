class Solution:
    def isValid(self, s: str) -> bool:
        if(len(s) % 2 != 0):
            return False
        
        stack = []

        for c in s:
            if c == '(':
                stack.append(')')
            if c == '{':
                stack.append('}')
            if c == '[':
                stack.append(']')
            if c == ')' or c == '}' or c == ']':
                if not stack:
                    return False
                if c != stack.pop():
                    return False
        
        return not stack
            