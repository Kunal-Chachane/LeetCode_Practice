class Solution(object):
    def addDigits(self, num):
        while num >= 10:
            sum = 0
            for i in str(num):
                sum += int(i)
            num = sum
        return num