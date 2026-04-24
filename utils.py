import re
from collections import defaultdict

def is_valid(edge):
    edge = edge.strip()
    return re.fullmatch(r"[A-Z]->[A-Z]", edge) and edge[0] != edge[-1]

def get_depth(tree):
    if not tree:
        return 0
    return 1 + max((get_depth(v) for v in tree.values()), default=0)

def process_data(data):
    valid_edges = []
    invalid_entries = []
    seen = set()
    duplicate_edges = []

    # Validate + duplicates
    for item in data:
        item = item.strip()
        if not is_valid(item):
            invalid_entries.append(item)
        else:
            if item in seen:
                if item not in duplicate_edges:
                    duplicate_edges.append(item)
            else:
                seen.add(item)
                valid_edges.append(item)

    graph = defaultdict(list)
    child_nodes = set()

    for edge in valid_edges:
        parent, child = edge.split("->")
        graph[parent].append(child)
        child_nodes.add(child)

    all_nodes = set(graph.keys()).union(child_nodes)
    roots = [n for n in all_nodes if n not in child_nodes]

    visited_global = set()
    hierarchies = []
    total_cycles = 0

    def dfs(node, visited):
        if node in visited:
            return {}, True

        visited.add(node)
        tree = {}

        for child in graph[node]:
            subtree, cycle = dfs(child, visited.copy())
            if cycle:
                return {}, True
            tree[child] = subtree

        return tree, False

    for root in roots:
        tree, cycle = dfs(root, set())

        if cycle:
            hierarchies.append({
                "root": root,
                "tree": {},
                "has_cycle": True
            })
            total_cycles += 1
        else:
            full_tree = {root: tree}
            hierarchies.append({
                "root": root,
                "tree": full_tree,
                "depth": get_depth(full_tree)
            })

    total_trees = len([h for h in hierarchies if "has_cycle" not in h])

    largest_root = ""
    max_depth = 0

    for h in hierarchies:
        if "depth" in h and h["depth"] > max_depth:
            max_depth = h["depth"]
            largest_root = h["root"]

    return {
        "user_id": "ramkishore",
        "email_id": "ee2177@srmist.edu.in",
        "college_roll_number": "RA2311004020171",
        "hierarchies": hierarchies,
        "invalid_entries": invalid_entries,
        "duplicate_edges": duplicate_edges,
        "summary": {
            "total_trees": total_trees,
            "total_cycles": total_cycles,
            "largest_tree_root": largest_root
        }
    }