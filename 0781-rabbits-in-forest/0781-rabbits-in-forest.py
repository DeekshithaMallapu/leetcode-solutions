class Solution:
    def numRabbits(self, answers):
        count = {}

        for x in answers:
            count[x] = count.get(x, 0) + 1

        rabbits = 0

        for x, freq in count.items():
            group_size = x + 1
            groups = (freq + group_size - 1) // group_size
            rabbits += groups * group_size

        return rabbits