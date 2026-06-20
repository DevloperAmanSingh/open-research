import httpx

from openresearch.clients.config import OpenAlexSettings


class OpenAlexClient:
    def __init__(self, settings: OpenAlexSettings | None = None) -> None:
        self.settings = settings or OpenAlexSettings()
        headers = {"User-Agent": f"openresearch (mailto:{self.settings.mailto})"}
        self._client = httpx.AsyncClient(base_url=self.settings.base_url, headers=headers,
                                         timeout=30.0)

    async def get_work_by_doi(self, doi: str) -> dict | None:  # type: ignore[type-arg]
        resp = await self._client.get(f"/works/doi:{doi}")
        if resp.status_code == 404:
            return None
        resp.raise_for_status()
        return resp.json()  # type: ignore[no-any-return]

    async def aclose(self) -> None:
        await self._client.aclose()
