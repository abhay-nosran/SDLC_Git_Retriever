import subprocess 
from typing import Tuple , List
from nodes import BlobNode 
def parse_blob(blob_hash: str, repo_dir: str = "git") -> Tuple[BlobNode, List[str]]:
    result = subprocess.run(
        ["git", "-C", repo_dir, "cat-file", "-s", blob_hash],
        capture_output=True,
        text=True,
        check=True,
    )

    size = int(result.stdout.strip())
    node = BlobNode(hash=blob_hash, size=size)

    return node, []