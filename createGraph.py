from neo4j import GraphDatabase
from typing import Dict, List
from nodes import Node

def persist_graph_to_neo4j(
    nodes: Dict[str, Node],
    adjacency: Dict[str, List[str]],
    uri: str,
    user: str,
    password: str,
):
    driver = GraphDatabase.driver(uri, auth=(user, password))

    def write_tx(tx):
        # Create / merge nodes
        for node in nodes.values():
            tx.run(
                """
                MERGE (n:GitObject {hash: $hash})
                SET n += $props
                """,
                hash=node.hash,
                props=node.to_dict(),
            )

        # Create relationships
        for src, neighbors in adjacency.items():
            for dst in neighbors:
                tx.run(
                    """
                    MATCH (a:GitObject {hash: $src})
                    MATCH (b:GitObject {hash: $dst})
                    MERGE (a)-[:REACHES]->(b)
                    """,
                    src=src,
                    dst=dst,
                )

    with driver.session() as session:
        session.execute_write(write_tx)

    driver.close()
