import subprocess
from typing import List, Tuple
from nodes import TreeNode

def parse_tree(tree_hash: str, repo_dir: str = "git") -> Tuple[TreeNode, List[str]]:
    result = subprocess.run(
        ["git", "-C", repo_dir, "cat-file", "-p", tree_hash],
        capture_output=True,
        text=True,
        check=True,
    )

    reachable_hashes: List[str] = []

    for line in result.stdout.splitlines():
        # Format: <mode> <type> <hash>\t<name>
        # Example: 100644 blob <hash>\tfile.txt
        parts = line.split()
        reachable_hashes.append(parts[2])

    node = TreeNode(hash=tree_hash)
    return node, reachable_hashes



