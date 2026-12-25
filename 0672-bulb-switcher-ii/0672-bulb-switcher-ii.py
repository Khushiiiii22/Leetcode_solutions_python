class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        states = set()

        for mask in range(16):

            used = bin(mask).count('1')

            if used > presses or (presses - used) % 2 != 0:
                continue

            bulbs = []

            for i in range(1, min(n, 6) + 1):

                on = 1

                if mask & 1:
                    on ^= 1

                if mask & 2 and i % 2 == 0:
                    on ^= 1

                if mask & 4 and i % 2 == 1:
                    on ^= 1

                if mask & 8 and i % 3 == 1:
                    on ^= 1

                bulbs.append(on)

            states.add(tuple(bulbs))

        return len(states)