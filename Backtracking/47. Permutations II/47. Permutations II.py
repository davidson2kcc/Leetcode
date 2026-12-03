from itertools import permutations
class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        l = set(list(permutations(nums)))
        k = []
        for i in l:
            k.append(list(i))
        return k