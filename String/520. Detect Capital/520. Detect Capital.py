class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        upper = word.upper()
        lower = word.lower()
        cap = word.capitalize()

        if upper == word:
            return True
        elif lower == word:
            return True
        elif cap == word:
            return True
        else:
            return False