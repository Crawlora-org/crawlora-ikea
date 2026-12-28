# IKEA API endpoint reference and client usage

This reference lists all 9 public IKEA API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/ikea`, `crawlora-ikea`, and `crawlora-ikea` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape IKEA locally; Crawlora is independent from and not endorsed by IKEA or its owners.

The package tracks the public API contract revision `6173d79ccc431ffcfb76db944da2003093bd9899` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `ikea`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `availability` | `availability` | `ikea.availability` | `GET /ikea/availability` | `item_no` (query, required), `country` (query, optional) | Get an IKEA item's real-time stock availability |
| `categories` | `categories` | `ikea.categories` | `GET /ikea/categories` | `q` (query, optional), `country` (query, optional), `language` (query, optional), `page` (query, optional), `page_size` (query, optional) | Discover IKEA category keys |
| `category` | `category` | `ikea.category` | `GET /ikea/category` | `category` (query, required), `country` (query, optional), `language` (query, optional), `offset` (query, optional), `size` (query, optional), `sort` (query, optional; values: `relevance`, `price-low`, `price-high`, `newest`, `rating`, `name`, `popular`, `width`, `height`, `depth`, `length`) | Browse an IKEA category |
| `product` | `product` | `ikea.product` | `GET /ikea/product` | `item_no` (query, required), `country` (query, optional), `language` (query, optional) | Get an IKEA product's detail |
| `reviews` | `reviews` | `ikea.reviews` | `GET /ikea/reviews` | `item_no` (query, required), `country` (query, optional), `language` (query, optional) | Get an IKEA item's highlighted customer reviews |
| `search` | `search` | `ikea.search` | `GET /ikea/search` | `q` (query, required), `country` (query, optional), `language` (query, optional), `size` (query, optional) | Search IKEA products |
| `store` | `store` | `ikea.store` | `GET /ikea/store` | `slug` (query, required), `country` (query, optional), `language` (query, optional) | Get an IKEA store's detail |
| `stores` | `stores` | `ikea.stores` | `GET /ikea/stores` | `country` (query, optional), `language` (query, optional) | List IKEA physical store locations |
| `suggest` | `suggest` | `ikea.suggest` | `GET /ikea/suggest` | `q` (query, required), `country` (query, optional), `language` (query, optional), `size` (query, optional) | Get IKEA search-box typeahead suggestions |

## Client forms

- JavaScript: import `IKEAClient` (also exported as `Client`) from `@crawlora-org/ikea`; use `new IKEAClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `IKEAClient` (also exported as `Client`) from `crawlora_ikea`; use `with IKEAClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncIKEAClient`, used with `async with` and `await`.
- Rust: add `crawlora-ikea` with Cargo; import `Client` and the generated operation parameter struct, then call `client.ikea.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-ikea/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
