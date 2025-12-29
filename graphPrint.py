from collections import defaultdict


def print_graph(nodes: dict, adjacencyList: dict) -> None:
    """
    Pretty-print the in-memory graph.

    nodes:
        Dict[(node_type, id), Node]

    adjacencyList:
        Dict[(node_type, id), List[(relationship, target_id, property)]]
    """

    print("\n" + "=" * 80)
    print("NODES")
    print("=" * 80)

    nodes_by_type = defaultdict(list)

    for (node_type, node_id), node in nodes.items():
        nodes_by_type[node_type].append(node)

    for node_type in sorted(nodes_by_type.keys()):
        print(f"\n[{node_type.upper()}]")
        for node in nodes_by_type[node_type]:
            try:
                print(" ", node.to_dict())
            except AttributeError:
                # fallback if node has no to_dict
                print(" ", vars(node))

    print("\n" + "=" * 80)
    print("EDGES")
    print("=" * 80)

    for (src_type, src_id), edges in adjacencyList.items():
        for relationship, target_id, prop in edges:
            if prop is not None:
                print(
                    f"({src_type}:{src_id}) -[{relationship} {{ {prop} }}]-> ({target_id})"
                )
            else:
                print(
                    f"({src_type}:{src_id}) -[{relationship}]-> ({target_id})"
                )

    print("\n" + "=" * 80)
