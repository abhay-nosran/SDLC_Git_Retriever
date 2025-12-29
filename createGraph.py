from neo4j import GraphDatabase
from typing import Dict, Tuple, List
from dotenv import load_dotenv
import os

load_dotenv()


def persist_graph_to_neo4j(
    nodes: Dict[Tuple[str, str], object],
    adjacencyList: Dict[
        Tuple[str, str],
        List[Tuple[str, Tuple[str, str], str | None]]
    ],
):
    uri = os.environ["URI"]
    user = os.environ["USER"]
    password = os.environ["PASSWORD"]

    driver = GraphDatabase.driver(uri, auth=(user, password))

    def write_tx(tx):
        # -------------------------
        # Create / merge nodes
        # -------------------------
        for (node_type, node_id), node in nodes.items():
            label = node_type.capitalize()

            tx.run(
                f"""
                MERGE (n:GitObject:{label} {{id: $id, type: $type}})
                SET n += $props
                """,
                id=node_id,
                type=node_type,
                props=node.to_dict(),
            )

        # -------------------------
        # Create relationships
        # -------------------------
        for (src_type, src_id), edges in adjacencyList.items():
            for rel, (dst_type, dst_id), prop in edges:

                if prop is not None:
                    tx.run(
                        f"""
                        MATCH (a:GitObject {{id: $src_id, type: $src_type}})
                        MATCH (b:GitObject {{id: $dst_id, type: $dst_type}})
                        MERGE (a)-[r:{rel}]->(b)
                        SET r.name = $prop
                        """,
                        src_id=src_id,
                        src_type=src_type,
                        dst_id=dst_id,
                        dst_type=dst_type,
                        prop=prop,
                    )
                else:
                    tx.run(
                        f"""
                        MATCH (a:GitObject {{id: $src_id, type: $src_type}})
                        MATCH (b:GitObject {{id: $dst_id, type: $dst_type}})
                        MERGE (a)-[:{rel}]->(b)
                        """,
                        src_id=src_id,
                        src_type=src_type,
                        dst_id=dst_id,
                        dst_type=dst_type,
                    )

    with driver.session() as session:
        session.execute_write(write_tx)

    driver.close()
