# state.py

# Data Structure to be created after phase 1 

# git_nodes: Dict[(node_type, hash), GitObjectNode]
# file_nodes: Dict[path, FileNode]
# blob_appearances: Dict[id, BlobAppearanceNode]
# adjacencyList: Dict[identifier , list[relationship , destinationIdentifier , property]]

visitedCommitHash = set()
nodes = {}
adjacencyList = {}
