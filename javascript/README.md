# @crawlora-org/ikea — IKEA API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted IKEA API.
It exposes 9 API endpoints for product search, product details, categories, availability and store discovery through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-javascript-homepage). It does not run a browser or scrape IKEA locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by IKEA or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-javascript-pricing)

## Install

```sh
npm install @crawlora-org/ikea
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { IKEAClient } from "@crawlora-org/ikea";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new IKEAClient({ apiKey });
const result1 = await client.search({ q: "desk" });
console.log(result1);
const result2 = await client.categories({});
console.log(result2);
```

The client also exports `Client` as an alias for `IKEAClient`. Operation
methods are available directly in camelCase and through the `ikea`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-ikea/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-ikea/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported IKEA API endpoints

This package exposes each route below as a direct method and through the `ikea` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-ikea/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
