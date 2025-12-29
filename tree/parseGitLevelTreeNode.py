import subprocess
from typing import List, Tuple
from nodes import TreeNode


def parse_tree(
    tree_hash: str,
    repo_dir: str = "git"
) -> Tuple[TreeNode, List[Tuple[str, str, str, str]]]:
    """
    Parse a Git tree object.

    Returns:
    - TreeNode
    - reachable: List of (child_hash, relationship, child_type, name)

    relationship is always "CONTAINS"
    child_type is either "blob" or "tree"
    name is the path segment
    """

    result = subprocess.run(
        ["git", "-C", repo_dir, "cat-file", "-p", tree_hash],
        capture_output=True,
        text=True,
        check=True,
    )

    reachable: List[Tuple[str, str, str, str]] = []

    for line in result.stdout.splitlines():
        meta, name = line.split("\t", 1)
        parts = meta.split()

        raw_type = parts[1]      # "tree" | "blob"
        child_hash = parts[2]

        if raw_type not in ("tree", "blob"):
            raise RuntimeError(f"Unexpected tree entry type: {raw_type}")

        reachable.append(
            (child_hash, "CONTAINS", raw_type, name)
        )

    node = TreeNode(
        hash=tree_hash,
        entry_count=len(reachable),
    )

    return node, reachable
