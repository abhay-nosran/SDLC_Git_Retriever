from state import nodes, adjacencyList
from nodes import FileNode


def createFileNode(path: str) -> str:
    """
    Create File node if it does not exist and return its identifier.
    """

    fileId = path
    fileKey = ("file", fileId)

    if fileKey not in nodes:
        fileNode = FileNode(path=path)
        nodes[fileKey] = fileNode
        adjacencyList[fileKey] = []

    return fileId
