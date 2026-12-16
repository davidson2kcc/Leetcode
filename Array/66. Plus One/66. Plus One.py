class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        s = ""
        for i in digits:
            s += str(i)
        n = str(int(s)+1)
        s = []
        for i in n:
            s.append(int(i))
        return s