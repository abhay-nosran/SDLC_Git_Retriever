import subprocess
from nodes import BlobNode


def parse_blob(blobHash: str, repo_dir: str = "git") -> BlobNode:
    """
    Parse a Git blob object.

    Phase-1 responsibilities:
    - Determine blob size
    - Create BlobNode
    - NO content parsing
    - NO semantics
    - NO context (commit/path)

    :param blobHash: Git blob hash
    :param repo_dir: Path to cloned git repo
    :return: BlobNode
    """

    # get blob size (content not read)
    result = subprocess.run(
        ["git", "-C", repo_dir, "cat-file", "-s", blobHash],
        capture_output=True,
        text=True,
        check=True,
    )

    size = int(result.stdout.strip())

    return BlobNode(
        hash=blobHash,
        size=size,
        is_binary=None,  # intentionally unknown in Phase 1
        mime=None,       # intentionally unknown in Phase 1
    )
