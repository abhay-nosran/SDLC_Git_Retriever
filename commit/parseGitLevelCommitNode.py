import subprocess
from typing import List, Tuple
from nodes import CommitNode


def parse_commit(commit_hash: str, repo_dir: str = "git") -> Tuple[CommitNode, List[Tuple[str, str]]]:
    result = subprocess.run(
        ["git", "-C", repo_dir, "cat-file", "-p", commit_hash],
        capture_output=True,
        text=True,
        check=True,
    )

    lines = result.stdout.splitlines()

    tree_hash = None
    parent_hashes: List[str] = []
    author = committer = None
    author_time = commit_time = None
    message_lines: List[str] = []

    i = 0
    while i < len(lines):
        line = lines[i]

        if line.startswith("tree "):
            tree_hash = line.split()[1]

        elif line.startswith("parent "):
            parent_hashes.append(line.split()[1])

        elif line.startswith("author "):
            raw = line[len("author "):]
            parts = raw.rsplit(" ", 2)
            author = parts[0]
            author_time = int(parts[1])

        elif line.startswith("committer "):
            raw = line[len("committer "):]
            parts = raw.rsplit(" ", 2)
            committer = parts[0]
            commit_time = int(parts[1])

        elif line == "":
            message_lines = lines[i + 1 :]
            break

        i += 1

    if tree_hash is None:
        raise RuntimeError(f"Commit {commit_hash} has no tree")

    node = CommitNode(
        hash=commit_hash,
        tree_hash=tree_hash,
        parent_hashes=parent_hashes,
        author=author,
        committer=committer,
        author_time=author_time,
        commit_time=commit_time,
        message="\n".join(message_lines).strip(),
        signed=False,  # gpgsig intentionally ignored in Phase 1
    )

    reachable: List[Tuple[str, str]] = []

    for parent in parent_hashes:
        reachable.append((parent, "HAS_PARENT"))

    reachable.append((tree_hash, "POINTS_TO_TREE"))

    return node, reachable
