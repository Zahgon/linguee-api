import httpx

from linguee_api.downloaders.interfaces import DownloaderError, IDownloader

ERROR_503 = (
    "The Linguee server returned 503. The API proxy was temporarily blocked by "
    "Linguee. For more details, see https://github.com/imankulov/linguee-api#"
    "the-api-server-returns-the-linguee-server-returned-503"
)


class HTTPXDownloader(IDownloader):
    """
    Real downloader.

    Sends request to linguee.com to read the page.
    """

    async def download(self, url: str) -> str:
        pass
