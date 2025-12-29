from state import nodes, adjacencyList
from nodes import BlobAppearanceNode
from fileNode.createFileNode import createFileNode


def createBlobAppearance(blobHash: str, commitHash: str, path: str) -> str:
    """
    Create BlobAppearance node if it does not exist and return its identifier.

    Responsibilities:
    - Create BlobAppearance node
    - Delegate File creation to createFileNode
    - Attach AT_PATH edge from BlobAppearance → File

    NO Blob logic here.
    """

    blobAppearanceId = f"{blobHash}@{commitHash}@{path}"
    blobAppearanceKey = ("blob_appearance", blobAppearanceId)

    # ----------------------------
    # Ensure File node exists (delegate)
    # ----------------------------
    fileId = createFileNode(path)
    fileKey = ("file", fileId)

    # ----------------------------
    # Create BlobAppearance node if needed
    # ----------------------------
    if blobAppearanceKey not in nodes:
        blobAppearanceNode = BlobAppearanceNode(
            blob_hash=blobHash,
            commit_hash=commitHash,
            path=path
        )
        nodes[blobAppearanceKey] = blobAppearanceNode
        adjacencyList[blobAppearanceKey] = []

        # BlobAppearance → File (path binding)
        adjacencyList[blobAppearanceKey].append(
            ("AT_PATH", fileKey, None)
        )

    return blobAppearanceId
