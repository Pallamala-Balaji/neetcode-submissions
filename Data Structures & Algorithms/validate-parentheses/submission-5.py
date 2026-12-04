class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)<=1:
            return False
        stack=[]
        h={
            ")":"(",
            "]":"[",
            "}":"{"
        }
        for i in s:
            if i in h  and stack:
                if h[i]==stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        return len(stack)==0

            

        