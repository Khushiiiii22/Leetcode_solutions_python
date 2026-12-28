class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Calculate existing bulb coverage
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1

        # Build coverage information
        covered = [False] * n
        count = 0

        for i in range(n):
            count += diff[i]
            covered[i] = count > 0

        # Greedily install additional bulbs
        ans = 0

        for i in range(n):
            if not covered[i]:
                ans += 1

                # Install bulb at i + 1
                for j in range(i, min(n, i + 3)):
                    covered[j] = True

        return ans