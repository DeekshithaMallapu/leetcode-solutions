class Solution:
    def digitSum(self, s, k):
        while len(s) > k:
            res = ""
            for i in range(0, len(s), k):
                res += str(sum(int(x) for x in s[i:i+k]))
            s = res
        return s
        