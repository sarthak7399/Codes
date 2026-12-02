# https://leetcode.com/problems/smallest-string-with-swaps/

# Example 1:
# Input: s = "dcab", pairs = [[0,3],[1,2]]
# Output: "bacd"
# Explaination: 
# Swap s[0] and s[3], s = "bcad"
# Swap s[1] and s[2], s = "bacd"

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)

        # Initialise each index as its own parent
        parent = list(range(n))

        # Rank is used to keep the Union-Find tree balanced
        rank = [0] * n

        # Find the root parent of a node using path compression
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        # Merge two connected components using union by rank
        def unite(x, y):
            px, py = find(x), find(y)

            # If both nodes already belong to the same component, return
            if px == py:
                return

            # Attach the smaller-rank tree under the larger-rank tree
            if rank[px] < rank[py]:
                px, py = py, px

            parent[py] = px

            # If both trees have the same rank, increase the new root's rank
            if rank[px] == rank[py]:
                rank[px] += 1

        # Connect all index pairs that are allowed to be swapped
        for a, b in pairs:
            unite(a, b)

        # Store characters and their corresponding indices
        # belonging to each connected component
        chars = {}
        indices = {}

        for i in range(n):
            root = find(i)

            # Initialise lists for a new connected component
            if root not in chars:
                chars[root] = []
                indices[root] = []

            # Group characters and their original indices by root
            chars[root].append(s[i])
            indices[root].append(i)

        # Create a mutable copy of the original string
        arr = list(s)

        # Process each connected component independently
        for root in chars:

            # Sort characters alphabetically to get the smallest arrangement
            ch = sorted(chars[root])

            # Sort indices to place smaller characters at earlier positions
            idx = sorted(indices[root])

            # Assign sorted characters to their corresponding sorted indices
            for i in range(len(ch)):
                arr[idx[i]] = ch[i]

        # Convert the character list back into a string
        return ''.join(arr)