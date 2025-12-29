from state import nodes, adjacencyList
from blob.parseGitLevelBlobNode import parse_blob
from blobAppearance.createBlobAppearance import createBlobAppearance


def parseBlob(blobHash: str, commit: str, path: str) -> None:
    """
    Create Blob node (if needed), BlobAppearance node,
    and connect them via structural edges.

    :param blobHash: Git blob hash
    :param commit: Commit hash where this blob appears
    :param path: Full path of the blob in that commit
    """

    if commit is None or path is None:
        raise RuntimeError("parseBlob called without commit or path context")

    blobKey = ("blob", blobHash)

    # ----------------------------
    # 1. Create Blob node if needed
    # ----------------------------
    if blobKey not in nodes:
        blobNode = parse_blob(blobHash)
        nodes[blobKey] = blobNode
        adjacencyList[blobKey] = []

    # ----------------------------
    # 2. Create BlobAppearance (ID only)
    # ----------------------------
    blobAppearanceId = createBlobAppearance(
        blobHash=blobHash,
        commitHash=commit,
        path=path
    )

    blobAppearanceKey = ("blob_appearance", blobAppearanceId)

    # ----------------------------
    # 3. Create edges (idempotent-safe)
    # ----------------------------

    # BlobAppearance -> Blob
    adjacencyList[blobAppearanceKey].append(
        ("OF_BLOB",blobKey , None)
    )

    # Blob -> BlobAppearance (optional but useful)
    adjacencyList[blobKey].append(
        ("HAS_APPEARANCE", blobAppearanceKey, None)
    )
