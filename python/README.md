# crawlora-ikea — IKEA API client for Python

Python client for Crawlora's hosted IKEA API. It exposes 9 API endpoints covering product search, product details, categories, availability and store discovery. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-python-homepage); the package does not run a browser or scrape
IKEA locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
IKEA or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-python-pricing)

## Install

```sh
python -m pip install crawlora-ikea
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_ikea import IKEAClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with IKEAClient(api_key=api_key) as client:
    result_1 = client.search(q='desk')
    print(result_1)
    result_2 = client.categories()
    print(result_2)
```

The package also exports `Client` as an alias for `IKEAClient`. Operation
methods are available directly in snake_case and through the `ikea`
group. The async package client is `AsyncIKEAClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-ikea/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-ikea/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_ikea import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='desk')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-ikea/blob/main/examples/python.py) for a complete usage example.

## Supported IKEA API endpoints

This package exposes every route below through direct snake_case methods and the `ikea` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-ikea/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/ikea/availability` | `ikea-availability` | Get an IKEA item's real-time stock availability |
| `GET` | `/ikea/categories` | `ikea-categories` | Discover IKEA category keys |
| `GET` | `/ikea/category` | `ikea-category` | Browse an IKEA category |
| `GET` | `/ikea/product` | `ikea-product` | Get an IKEA product's detail |
| `GET` | `/ikea/reviews` | `ikea-reviews` | Get an IKEA item's highlighted customer reviews |
| `GET` | `/ikea/search` | `ikea-search` | Search IKEA products |
| `GET` | `/ikea/store` | `ikea-store` | Get an IKEA store's detail |
| `GET` | `/ikea/stores` | `ikea-stores` | List IKEA physical store locations |
| `GET` | `/ikea/suggest` | `ikea-suggest` | Get IKEA search-box typeahead suggestions |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
