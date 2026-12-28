# Crawlora IKEA API client for Ruby (`crawlora-ikea`)

This Ruby gem calls Crawlora's hosted IKEA API at `https://api.crawlora.net/api/v1`. It exposes 9 endpoints covering product search, product details, categories, availability and store discovery; it does not call or scrape IKEA directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-ruby-pricing)

## Install

```ruby
gem "crawlora-ikea"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/ikea"

client = Crawlora::Ikea::Client.new
result = client.request("ikea-search", JSON.parse("{\"q\": \"desk\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 9 API operations.

```ruby
client = Crawlora::Ikea::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported IKEA API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-ikea/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-ikea) for account setup, the API operation reference, and release history.
