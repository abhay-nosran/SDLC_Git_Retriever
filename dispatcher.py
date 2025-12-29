from utils.getHashes import resolve_object_type
from commit.parseCommit import parseCommit
from tree.parseTree import parseTree
from blob.parseBlob import parseBlob

def dispatch_git_object(obj_hash: str , commit : str = None, path : str = None) -> None:
    """
    Input : hash
    Detect the git object type and call the appropriate parser.
    Parser is responsible for:
    - node creation
    - edge creation
    - deduplication logic (if any)

    Output : None
    """

    obj_type = resolve_object_type(obj_hash)

    if obj_type == "commit":
        parseCommit(obj_hash)

    elif obj_type == "tree":
        # tree REQUIRES commit context
        if commit is None:
            raise RuntimeError(
                f"Tree {obj_hash} dispatched without commit context"
            )
        parseTree(obj_hash , commit , path)

    elif obj_type == "blob":
         # blob REQUIRES commit + path
        if commit is None or path is None:
            raise RuntimeError(
                f"Blob {obj_hash} dispatched without commit/path context"
            )
        parseBlob(obj_hash , commit , path)

    else:
        # tag or unsupported objects are ignored in Phase 1
        pass
