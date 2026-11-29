class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        size = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            ra = find(a)
            rb = find(b)

            if ra == rb:
                return

            if size[ra] < size[rb]:
                ra, rb = rb, ra

            parent[rb] = ra
            size[ra] += size[rb]

        result = []

        for u, v in requests:
            ru = find(u)
            rv = find(v)

            # Already in the same group
            if ru == rv:
                result.append(True)
                continue

            # Check restrictions
            blocked = False

            for x, y in restrictions:
                rx = find(x)
                ry = find(y)

                if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                    blocked = True
                    break

            if blocked:
                result.append(False)
            else:
                union(ru, rv)
                result.append(True)

        return result