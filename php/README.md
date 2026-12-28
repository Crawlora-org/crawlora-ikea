# Crawlora IKEA API client for PHP (`crawlora/ikea`)

This PHP package calls Crawlora's hosted IKEA API at `https://api.crawlora.net/api/v1`. It exposes 9 endpoints covering product search, product details, categories, availability and store discovery. It does not call or scrape IKEA directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-php-pricing)

## Install

```sh
composer require crawlora/ikea
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Ikea\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("ikea-search", ['q' => 'desk']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 9 API operations.

## Supported IKEA API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-ikea/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=ikea-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-ikea). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-ikea/blob/main/docs/usage.md).
