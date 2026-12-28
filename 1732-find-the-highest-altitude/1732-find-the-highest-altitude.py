class Solution(object):
    def largestAltitude(self, gain):
        current = 0
        maximum = 0
        for i in range(len(gain)):
            current = current + gain[i]
            maximum = max(maximum, current)
        return maximum    