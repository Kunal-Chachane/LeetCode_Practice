class Solution(object):
    def countDigits(self, num):
        count = 0
        for i in str(num):
            digit = int(i)
            if num % digit == 0:
                count += 1
        return count