class Solution(object):
    def addToArrayForm(self, num, k):
        result = 0
        for i in range(len(num)):
            result = result * 10 + num[i]
        result = result + k
        ans = []
        while result > 0:
            digit = result % 10
            ans.append(digit)
            result = result // 10
        ans.reverse()
        return ans