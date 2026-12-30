class Solution(object):
    def findLucky(self, arr):
        seen = {}
        lucky = -1
        for num in arr:
            if num in seen:
                seen[num] += 1
            else:
                seen[num] = 1
        largest = -1
        for num in seen:
            if num == seen[num]:
                lucky = num
            if lucky > largest:
                largest = lucky
        return largest