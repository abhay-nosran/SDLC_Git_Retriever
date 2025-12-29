from state import nodes, adjacencyList
from tree.parseGitLevelTreeNode import parse_tree as parser

SKIP_FILES = {
    ".DS_Store",
    "Thumbs.db",
}

SKIP_DIRS = {
    ".git",
    "node_modules",
    "__pycache__",
}


def parseTree(treeHash: str, commit: str, path: str) -> None:
    """
    Docstring for parseTree

    :param treeHash: Unique Identifier of the Tree Node
    :type treeHash: str

    :param commit : Tells Tree is currently under which commit
    :type commit : str

    :param path: Contains path including the current TreeNode
    :type path: str
    """
    from dispatcher import dispatch_git_object
    # print("TREE:", treeHash, commit, path)

    if commit is None:
        raise RuntimeError("parseTree called without commit context")

    treeKey = ("tree", treeHash)

    # create tree node + adjacency exactly once
    if treeKey not in nodes:

        treeNode, reachable = parser(treeHash)

        nodes[treeKey] = treeNode
        adjacencyList[treeKey] = []

        for targetHash, relationship, childType , childName in reachable:
            adjacencyList[treeKey].append(
                (relationship, (childType,targetHash), childName)
            )

    # traverse children with accumulated path
    for relationship, (childType , targetHash) ,childName in adjacencyList[treeKey]:

        # skip unwanted files
        if childName in SKIP_FILES:
            continue

        # skip unwanted directories
        if relationship == "CONTAINS" and childName in SKIP_DIRS:
            continue
        newpath = f"{path}/{childName}"

        dispatch_git_object(
            targetHash,
            commit=commit,
            path=newpath
        )
