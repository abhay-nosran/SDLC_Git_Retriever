from utils.cloneRepo import cloneRepo
from utils import getHashes , createNode
from collections import deque
from createGraph import persist_graph_to_neo4j
from dotenv import load_dotenv
import os 
load_dotenv()


url = input("Enter the url of git repo") 
# clone that repo inside ./git/ folder 

cloneRepo(url) 
print("Repo is Cloned successfully")

# get the remote hashes 
entryHashes = getHashes.get_origin_remote_hashes()

#initialise the DataStructure 
queue = deque(entryHashes)        # FIFO queue
visited = set()                    # visited hashes
nodes = {}                         # hash -> Node
adjacency = {}                     # hash -> list of hashes


while queue:
    h = queue.pop()

    if h in visited:
        continue

    visited.add(h)

    obj_type = getHashes.resolve_object_type(h)   # commit | tree | blob

    node, neigh = createNode.create_node(obj_type, h)
    nodes[h] = node

    # direct initialization (no incremental extend)
    adjacency[h] = neigh

    # enqueue all neighbors (duplicates pruned by visited)
    queue.extend(neigh)


#give these nodes and adjcenct list to the graph database
persist_graph_to_neo4j(
    nodes=nodes,
    adjacency=adjacency,
    uri= os.getenv("URI"),
    user=os.getenv("USER"),
    password=os.getenv("PASSWORD")
)

# def print_graph(nodes: dict, adjacency: dict) -> None:
#     """
#     Prints a directed Git object graph to the console.

#     Format:
#       <node_type>:<hash>
#         -> <child_type>:<child_hash>
#     """

#     for h in sorted(nodes.keys()):
#         node = nodes[h]
#         node_type = node.node_type

#         print(f"{node_type.upper()} {h}")

#         for nh in adjacency.get(h, []):
#             child = nodes.get(nh)
#             child_type = child.node_type if child else "UNKNOWN"
#             print(f"  └──▶ {child_type.upper()} {nh}")

#         print()  # blank line between nodes

# print_graph(nodes,adjacency)




