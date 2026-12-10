class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans=[0]*len(temperatures)
        stack=[]

        for i in range(len(temperatures)):
            curr=temperatures[i]
            while stack and curr>temperatures[stack[-1]]:
                prev=stack.pop()
                ans[prev]=i-prev

            stack.append(i)
        return ans
        