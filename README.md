# IKEA clients for Crawlora

Official Crawlora client packages for the hosted IKEA API. Access 9 API endpoints covering product search, product details, categories, availability and store discovery from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape IKEA locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by IKEA or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/ikea`](javascript/README.md)
- Python: [`crawlora-ikea`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-ikea`](go.mod)
- Ruby: [`crawlora-ikea`](ruby/README.md)
- Java: [`net.crawlora:crawlora-ikea:0.1.0`](java/README.md)
- PHP: [`crawlora/ikea`](php/README.md)
- Rust: [`crawlora-ikea`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 9 selected public IKEA API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
