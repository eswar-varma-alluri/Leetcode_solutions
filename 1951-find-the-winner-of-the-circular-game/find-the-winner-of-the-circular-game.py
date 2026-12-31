class Solution(object):
    def findTheWinner(self, n, k):
        frnds = list(range(1, n+1))
        index = 0

        while len(frnds) > 1:
            index = (index+k-1) % len(frnds)
            frnds.pop(index)

        return frnds[0]