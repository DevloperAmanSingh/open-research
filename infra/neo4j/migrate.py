"""Apply Neo4j .cypher migrations in lexical order (idempotent statements)."""
import pathlib

from openresearch.clients import Neo4jStore

MIGRATIONS = pathlib.Path(__file__).parent / "migrations"


def main() -> None:
    store = Neo4jStore()
    for path in sorted(MIGRATIONS.glob("*.cypher")):
        statements = [s.strip() for s in path.read_text().split(";") if s.strip()]
        for stmt in statements:
            store.run(stmt)
        print(f"applied {path.name} ({len(statements)} statements)")
    store.close()


if __name__ == "__main__":
    main()
