from typing import Tuple, List
from nodes import Node
from utils.parseCommit import parse_commit 
from utils.parseTree import parse_tree
from utils.parseBlob import parse_blob

def create_node(object_type: str, obj_hash: str, repo_dir: str = "git") \
        -> Tuple[Node, List[str]]:

    if object_type == "commit":
        return parse_commit(obj_hash, repo_dir)

    elif object_type == "tree":
        return parse_tree(obj_hash, repo_dir)

    elif object_type == "blob":
        return parse_blob(obj_hash, repo_dir)

    else:
        raise ValueError(f"Unsupported git object type: {object_type}")
