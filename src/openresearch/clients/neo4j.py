from typing import Any

from neo4j import GraphDatabase

from openresearch.clients.config import Neo4jSettings


class Neo4jStore:
    def __init__(self, settings: Neo4jSettings | None = None) -> None:
        self.settings = settings or Neo4jSettings()
        self._driver = GraphDatabase.driver(
            self.settings.uri, auth=(self.settings.user, self.settings.password)
        )

    def healthcheck(self) -> bool:
        with self._driver.session() as s:
            list(s.run("RETURN 1 AS ok"))
        return True

    def run(self, cypher: str, **params: Any) -> list[dict[str, Any]]:
        with self._driver.session() as s:
            return [dict(r) for r in s.run(cypher, **params)]

    def close(self) -> None:
        self._driver.close()
