class Solution:
    def countAsterisks(self, s: str) -> int:
        h = 0
        c = 0

        for i in s:
            if i == "|":
                c += 1

            elif i == "*" and c % 2 == 0:
                h += 1

        return h