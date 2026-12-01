# crawlora-luma — Luma API client for Python

Python client for Crawlora's hosted Luma API. It exposes 13 API endpoints covering public event, calendar, category, and place discovery. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-python-homepage); the package does not run a browser or scrape
Luma locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Luma or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-python-pricing)

## Install

```sh
python -m pip install crawlora-luma
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_luma import LumaClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with LumaClient(api_key=api_key) as client:
    result_1 = client.categories()
    print(result_1)
    result_2 = client.places(latitude=40.7128, longitude=-74.006)
    print(result_2)
```

The package also exports `Client` as an alias for `LumaClient`. Operation
methods are available directly in snake_case and through the `luma`
group. The async package client is `AsyncLumaClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-luma/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-luma/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_luma import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.categories()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-luma/blob/main/examples/python.py) for a complete usage example.

## Supported Luma API endpoints

This package exposes every route below through direct snake_case methods and the `luma` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-luma/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/luma/calendar` | `luma-calendar` | Get a public Luma calendar |
| `GET` | `/luma/calendar-events` | `luma-calendar-events` | List events for a public Luma calendar |
| `GET` | `/luma/categories` | `luma-categories` | List Luma event categories |
| `GET` | `/luma/category` | `luma-category` | Get a Luma event category |
| `GET` | `/luma/category-events` | `luma-category-events` | List and search events in a Luma category |
| `GET` | `/luma/discover` | `luma-discover` | Get Luma's discovery page for a location |
| `GET` | `/luma/event` | `luma-event` | Get a public Luma event |
| `GET` | `/luma/place` | `luma-place` | Get a Luma place |
| `GET` | `/luma/place-calendars` | `luma-place-calendars` | List public calendars for a Luma place |
| `GET` | `/luma/place-events` | `luma-place-events` | List and search public events for a Luma place |
| `GET` | `/luma/places` | `luma-places` | List Luma places |
| `GET` | `/luma/user` | `luma-user` | Get a public Luma user profile |
| `GET` | `/luma/user-events` | `luma-user-events` | List the public events a Luma user hosts |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
