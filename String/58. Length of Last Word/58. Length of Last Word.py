class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        
        e = s.strip()
        if " " not in e:
            return len(e)
        else:
            for i in range(len(e)-1,0,-1):
                if e[i] == " ":
                    return len(e)-1-i