import subprocess
from typing import List, Tuple
from nodes import CommitNode 

def parse_commit(commit_hash: str, repo_dir: str = "git") -> Tuple[CommitNode, List[str]]:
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
            author = line[len("author "):]
            author_time = int(author.rsplit(" ", 1)[1])

        elif line.startswith("committer "):
            committer = line[len("committer "):]
            commit_time = int(committer.rsplit(" ", 1)[1])

        elif line == "":
            message_lines = lines[i + 1 :]
            break

        i += 1

    node = CommitNode(
        hash=commit_hash,
        tree_hash=tree_hash,
        parent_hashes=parent_hashes,
        author=author,
        committer=committer,
        author_time=author_time,
        commit_time=commit_time,
        message="\n".join(message_lines).strip(),
        signed=False,
    )

    reachable_hashes = parent_hashes + [tree_hash]

    return node, reachable_hashes
