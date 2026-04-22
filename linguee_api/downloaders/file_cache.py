import pathlib
import urllib.parse
from typing import Optional

from linguee_api.downloaders.interfaces import ICache, IDownloader


class FileCache(ICache):
    """File Cache."""

    def __init__(self, cache_directory: pathlib.Path, upstream: IDownloader):
        self.cache_directory = cache_directory
        self.upstream = upstream
        self.cache_directory.mkdir(parents=True, exist_ok=True)

    async def get_from_cache(self, url: str) -> Optional[str]:
        pass

    async def put_to_cache(self, url: str, page: str) -> None:
        pass

    def _get_page_file(self, url: str) -> pathlib.Path:
        pass
