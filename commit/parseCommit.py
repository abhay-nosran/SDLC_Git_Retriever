from state import visitedCommitHash, nodes, adjacencyList
from commit.parseGitLevelCommitNode import parse_commit as parser

def parseCommit(commitHash: str) -> None:
    """
    Create a Commit Node and return nothing as identifier is already known to caller
    """
    from dispatcher import dispatch_git_object
    if commitHash in visitedCommitHash:
        return

    # mark commit as visited
    visitedCommitHash.add(commitHash)

    # call the function to parse the commit from git
    commitNode, reachable = parser(commitHash)

    # add node to Data Structure
    nodes[("commit", commitHash)] = commitNode
    adjacencyList[("commit", commitHash)] = []

    # reachable list of (hash , relationship)
    # relationship can be "HAS_PARENT" -> commitHash , "POINTS_TO_TREE" -> treeHash
    for target_hash, relationship in reachable:

        # commit graph traversal
        if relationship == "HAS_PARENT":
            dispatch_git_object(target_hash)
            adjacencyList[("commit", commitHash)].append(
                ("HAS_PARENT", ("commit", target_hash), None)
            )

        # tree traversal must include context
        elif relationship == "POINTS_TO_TREE":
            dispatch_git_object(
                target_hash,
                commit=commitHash,
                path="."
            )
            adjacencyList[("commit", commitHash)].append(
                ("POINTS_TO_TREE", ("tree", target_hash), None)
            )

