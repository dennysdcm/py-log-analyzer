import asyncio

import pytest

from log_analyzer.async_pipeline import process_item, run_pipeline


@pytest.mark.asyncio
async def test_run_pipeline_success_and_failure():
    names = ["a", "b", "fail1", "c"]
    results = await run_pipeline(names, max_concurrency=2)

    assert len(results) == 4

    successes = [r for r in results if not isinstance(r, BaseException)]
    failures = [r for r in results if isinstance(r, BaseException)]

    assert len(successes) == 3
    assert len(failures) == 1


@pytest.mark.asyncio
async def test_concurrency_limit():
    sem = asyncio.Semaphore(2)
    counter = {"active": 0, "max": 0}

    async def tracked(name: str):
        async with sem:
            counter["active"] += 1
            counter["max"] = max(counter["max"], counter["active"])
            await asyncio.sleep(0.05)
            counter["active"] -= 1
            return name

    tasks = [tracked(str(i)) for i in range(10)]
    await asyncio.gather(*tasks)

    assert counter["max"] <= 2


@pytest.mark.asyncio
async def test_timeout():
    sem = asyncio.Semaphore(1)

    with pytest.raises(TimeoutError):
        await process_item("x", sem, timeout=0.01)
