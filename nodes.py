from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, List


class Node(ABC):
    """
    Base class for all Git graph nodes.
    Identity is defined strictly by `hash`.
    """

    def __init__(self, hash: str):
        self.hash = hash

    @property
    @abstractmethod
    def node_type(self) -> str:
        """Return node type: commit | tree | blob"""
        pass

    def to_dict(self) -> Dict[str, Any]:
        """Serialize common fields"""
        return {
            "type": self.node_type,
            "hash": self.hash,
        }

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Node) and self.hash == other.hash

    def __hash__(self) -> int:
        return hash(self.hash)


class CommitNode(Node):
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


class TreeNode(Node):
    def __init__(self, hash: str):
        super().__init__(hash)

    @property
    def node_type(self) -> str:
        return "tree"

    def to_dict(self) -> Dict[str, Any]:
        return super().to_dict()


class BlobNode(Node):
    def __init__(
        self,
        hash: str,
        size: Optional[int] = None,
    ):
        super().__init__(hash)
        self.size = size

    @property
    def node_type(self) -> str:
        return "blob"

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update(
            {
                "size": self.size,
            }
        )
        return data
