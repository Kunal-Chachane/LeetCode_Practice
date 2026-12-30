class Solution(object):
    def findLucky(self, arr):
        hashmap = {}
        for num in arr:
            hashmap[num] = hashmap.get(num, 0) + 1
        result = -1
        for num in hashmap:
            if num == hashmap[num]:
                result = max(result, num)
        return result