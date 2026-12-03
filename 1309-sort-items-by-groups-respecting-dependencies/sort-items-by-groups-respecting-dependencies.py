
from collections import defaultdict, deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int],
                  beforeItems: List[List[int]]) -> List[int]:

        # Assign a unique group to items having group -1
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs
        item_graph = defaultdict(list)
        group_graph = defaultdict(list)

        item_indegree = [0] * n
        group_indegree = [0] * m

        # Build dependency graphs
        for i in range(n):
            for prev in beforeItems[i]:
                if group[prev] == group[i]:
                    item_graph[prev].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sort function
        def topo_sort(graph, indegree, size):
            q = deque()

            for i in range(size):
                if indegree[i] == 0:
                    q.append(i)

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        q.append(nei)

            return result if len(result) == size else []

        # Sort groups
        sorted_groups = topo_sort(
            group_graph, group_indegree, m
        )

        if not sorted_groups:
            return []

        # Sort items
        sorted_items = topo_sort(
            item_graph, item_indegree, n
        )

        if not sorted_items:
            return []

        # Collect items group by group
        group_items = defaultdict(list)

        for item in sorted_items:
            group_items[group[item]].append(item)

        answer = []

        for g in sorted_groups:
            answer.extend(group_items[g])

        return answer

        