class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if not tokens:
            return 0
        
        stack=[]
        
        for ch in tokens:
            if ch in ['+','-','*','/']:
                first=int(stack.pop())
                second=int(stack.pop())
                
                if ch=='+':
                    stack.append(second+first)
                if ch=='-':
                    stack.append(second-first)
                if ch=='*':
                    stack.append(second*first)
                if ch=='/':
                    stack.append(second/first)
            else:
                stack.append(ch)
        
        return int(stack[-1])
