import pathlib
from typing import Optional

import aiosqlite

from linguee_api.downloaders.interfaces import ICache, IDownloader


class SQLiteCache(ICache):
    """SQLite Cache."""

    def __init__(self, cache_database: pathlib.Path, upstream: IDownloader):
        self.cache_database = cache_database
        self.upstream = upstream

    async def get_from_cache(self, url: str) -> Optional[str]:
        pass

    async def put_to_cache(self, url: str, page: str) -> None:
        pass

    async def _ensure_database_initialized(self):
        pass
