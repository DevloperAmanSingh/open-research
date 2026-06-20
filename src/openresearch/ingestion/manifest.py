import pathlib
import sqlite3

from openresearch.schemas import Paper


class PaperManifest:
    def __init__(self, path: str = ".data/manifest.db") -> None:
        p = pathlib.Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        self._con = sqlite3.connect(path)
        self._con.execute(
            "CREATE TABLE IF NOT EXISTS papers "
            "(paper_id TEXT PRIMARY KEY, content_hash TEXT, embed_version TEXT, data TEXT)"
        )
        self._con.commit()

    def is_ingested(self, paper_id: str, embed_version: str) -> bool:
        cur = self._con.execute(
            "SELECT 1 FROM papers WHERE paper_id=? AND embed_version=?", (paper_id, embed_version)
        )
        return cur.fetchone() is not None

    def record(self, paper: Paper, embed_version: str) -> None:
        self._con.execute(
            "INSERT OR REPLACE INTO papers VALUES (?,?,?,?)",
            (paper.paper_id, paper.content_hash, embed_version, paper.model_dump_json()),
        )
        self._con.commit()

    def list_papers(self) -> list[Paper]:
        rows = self._con.execute("SELECT data FROM papers").fetchall()
        return [Paper.model_validate_json(r[0]) for r in rows]
