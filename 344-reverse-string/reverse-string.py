class Solution(object):
    def reverseString(self, s, i=0, j=-1):

        if i >= len(s)//2:
            return

        temp = s[i]
        s[i] = s[j]
        s[j] = temp

        i = i + 1
        j = j - 1

        self.reverseString(s, i, j)