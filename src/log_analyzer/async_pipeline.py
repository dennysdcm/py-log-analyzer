import asyncio
from typing import Iterable


class DownloadError(Exception):
    pass


async def fake_download(name: str, delay: float) -> str:
    await asyncio.sleep(delay)
    if "fail" in name:
        raise DownloadError(f"Failed to download {name}")

    return f"content-of-{name}"


async def process_item(name: str, sem: asyncio.Semaphore, timeout: float = 2.0) -> str:
    async with sem:
        try:
            return await asyncio.wait_for(fake_download(name, 1.0), timeout=timeout)
        except asyncio.TimeoutError as e:
            raise TimeoutError(f"Timeout processing {name}") from e


async def run_pipeline(
    names: Iterable[str], max_concurrency: int = 5
) -> list[str | BaseException]:
    sem = asyncio.Semaphore(max_concurrency)

    tasks = [asyncio.create_task(process_item(name, sem)) for name in names]

    results = await asyncio.gather(*tasks, return_exceptions=True)

    return results
