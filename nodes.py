from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional


# ----------------------------
# Base: Git Object Nodes Only
# ----------------------------

class GitObjectNode(ABC):
    """
    Base class for immutable Git object nodes.
    Identity is defined by (node_type, hash).
    """

    def __init__(self, hash: str):
        self.hash = hash

    @property
    @abstractmethod
    def node_type(self) -> str:
        pass

    def to_dict(self) -> Dict[str, Any]:
        return {
            "type": self.node_type,
            "hash": self.hash,
        }

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, GitObjectNode)
            and self.node_type == other.node_type
            and self.hash == other.hash
        )

    def __hash__(self) -> int:
        return hash((self.node_type, self.hash))


# ----------------------------
# Commit
# ----------------------------

class CommitNode(GitObjectNode):
    def __init__(
        self,
        hash: str,
        tree_hash: str,
        parent_hashes: Optional[List[str]] = None,
        author: Optional[str] = None,
        committer: Optional[str] = None,
        author_time: Optional[int] = None,
        commit_time: Optional[int] = None,
        message: Optional[str] = None,
        signed: bool = False,
    ):
        super().__init__(hash)
        self.tree_hash = tree_hash
        self.parent_hashes = parent_hashes or []
        self.author = author
        self.committer = committer
        self.author_time = author_time
        self.commit_time = commit_time
        self.message = message
        self.signed = signed

    @property
    def node_type(self) -> str:
        return "commit"

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update(
            {
                "tree_hash": self.tree_hash,
                "parent_hashes": self.parent_hashes,
                "author": self.author,
                "committer": self.committer,
                "author_time": self.author_time,
                "commit_time": self.commit_time,
                "message": self.message,
                "signed": self.signed,
            }
        )
        return data


# ----------------------------
# Tree
# ----------------------------

class TreeNode(GitObjectNode):
    def __init__(self, hash: str, entry_count: Optional[int] = None):
        super().__init__(hash)
        self.entry_count = entry_count

    @property
    def node_type(self) -> str:
        return "tree"

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({"entry_count": self.entry_count})
        return data


# ----------------------------
# Blob
# ----------------------------

class BlobNode(GitObjectNode):
    def __init__(
        self,
        hash: str,
        size: Optional[int] = None,
        is_binary: Optional[bool] = None,
        mime: Optional[str] = None,
    ):
        super().__init__(hash)
        self.size = size
        self.is_binary = is_binary
        self.mime = mime

    @property
    def node_type(self) -> str:
        return "blob"

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update(
            {
                "size": self.size,
                "is_binary": self.is_binary,
                "mime": self.mime,
            }
        )
        return data


# ----------------------------
# Non-Git Structural Nodes
# ----------------------------

class FileNode:
    """
    Logical file path.
    Identity is defined strictly by path.
    """

    def __init__(self, path: str):
        self.path = path

    @property
    def node_type(self) -> str:
        return "file"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "type": self.node_type,
            "path": self.path,
        }

    def __eq__(self, other: object) -> bool:
        return isinstance(other, FileNode) and self.path == other.path

    def __hash__(self) -> int:
        return hash(self.path)


class BlobAppearanceNode:
    """
    Represents (blob, commit, path).
    Contextual placement of a blob.
    """

    def __init__(self, blob_hash: str, commit_hash: str, path: str):
        self.blob_hash = blob_hash
        self.commit_hash = commit_hash
        self.path = path
        self.id = f"{blob_hash}@{commit_hash}@{path}"

    @property
    def node_type(self) -> str:
        return "blob_appearance"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "type": self.node_type,
            "id": self.id,
            "blob_hash": self.blob_hash,
            "commit_hash": self.commit_hash,
            "path": self.path,
        }

    def __eq__(self, other: object) -> bool:
        return isinstance(other, BlobAppearanceNode) and self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)
