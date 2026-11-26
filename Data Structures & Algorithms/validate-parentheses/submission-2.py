class Solution:
    def isValid(self, s: str) -> bool:
        if not s or len(s)%2!=0:
            return False
        
        map_parentheses={
            ')':'(',
            '}':'{',
            ']':'['
        }

        stack=[]
        for ch in s:
            if ch in map_parentheses:
                if not stack:
                    return False
                if map_parentheses[ch] != stack.pop():
                    return False
            else:
                stack.append(ch)
        
        return len(stack)==0
