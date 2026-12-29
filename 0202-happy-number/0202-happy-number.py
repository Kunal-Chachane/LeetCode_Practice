class Solution(object):
    def isHappy(self, n):
        while n > 9:
            result = 0
            while n > 0:
                temp = n % 10
                result += temp ** 2
                n = n // 10
            n = result
        return n == 1 or n == 7