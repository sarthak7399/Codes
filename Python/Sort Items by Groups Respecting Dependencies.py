# https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/

# Example 1:
# Input: n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3,6],[],[],[]]
# Output: [6,3,4,1,5,2,0,7]

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        # Perform topological sorting using Kahn's Algorithm
        def toposort(before):
            # after[u] stores all nodes that depend on node u
            after = [[] for _ in before]

            # Build the adjacency list (dependency graph)
            for v, earlier in enumerate(before):
                for u in earlier:
                    after[u].append(v)

            # need[v] stores the number of prerequisites for node v
            need = list(map(len, before))

            # Initially, add all nodes with no dependencies to the queue
            ready = [v for v, count in enumerate(need) if not count]

            # Process nodes whose dependencies have been satisfied
            # The ready list grows as new nodes become available
            for u in ready:
                for v in after[u]:
                    # Reduce the remaining dependency count
                    need[v] -= 1

                    # If all dependencies are satisfied, add the node to the queue
                    if not need[v]:
                        ready.append(v)

            # If all nodes are processed, return the topological order
            # Otherwise, a cycle exists in the dependency graph
            return ready if len(ready) == len(before) else []

        # Assign a unique group to every item that does not belong to any group
        # This ensures that ungrouped items are treated as separate groups
        group = [g if g >= 0 else m + i for i, g in enumerate(group)]

        # Create the dependency list for groups
        # There can be at most m + n groups after assigning unique groups
        before_groups = [[] for _ in range(m + n)]

        # Build dependencies between groups based on item dependencies
        for i, g in enumerate(group):
            # Add the groups of all prerequisite items
            # Ignore dependencies between items belonging to the same group
            before_groups[g] += [
                group[j] for j in beforeItems[i] if group[j] != g
            ]

        # Topologically sort both individual items and groups
        items, groups = toposort(beforeItems), toposort(before_groups)

        # Map each group to its position in the topological group order
        rank = {g: r for r, g in enumerate(groups)}

        # Sort items according to their group's topological rank
        # This keeps items from the same group together
        # Return an empty list if either sorting detects a cycle
        return sorted(items, key=lambda i: rank[group[i]]) if items and groups else []