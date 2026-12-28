# Crawlora IKEA Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `9`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ikea | `ikea.availability` | `ikea-availability` | `GET /ikea/availability` | `item_no` (query String required)<br>`country` (query String) | `ApiKeyAuth` | `IkeaAvailabilityResponse` |  |
| ikea | `ikea.categories` | `ikea-categories` | `GET /ikea/categories` | `q` (query String)<br>`country` (query String)<br>`language` (query String)<br>`page` (query i64)<br>`page_size` (query i64) | `ApiKeyAuth` | `IkeaCategoriesResponse` |  |
| ikea | `ikea.category` | `ikea-category` | `GET /ikea/category` | `category` (query String required)<br>`country` (query String)<br>`language` (query String)<br>`offset` (query i64)<br>`size` (query i64)<br>`sort` (query String enum{relevance, price-low, price-high, newest, rating, name, popular, width, height, depth, length}) | `ApiKeyAuth` | `IkeaCategoryResponse` |  |
| ikea | `ikea.product` | `ikea-product` | `GET /ikea/product` | `item_no` (query String required)<br>`country` (query String)<br>`language` (query String) | `ApiKeyAuth` | `IkeaProductResponse` |  |
| ikea | `ikea.reviews` | `ikea-reviews` | `GET /ikea/reviews` | `item_no` (query String required)<br>`country` (query String)<br>`language` (query String) | `ApiKeyAuth` | `IkeaReviewsResponse` |  |
| ikea | `ikea.search` | `ikea-search` | `GET /ikea/search` | `q` (query String required)<br>`country` (query String)<br>`language` (query String)<br>`size` (query i64) | `ApiKeyAuth` | `IkeaSearchResponse` |  |
| ikea | `ikea.store` | `ikea-store` | `GET /ikea/store` | `slug` (query String required)<br>`country` (query String)<br>`language` (query String) | `ApiKeyAuth` | `IkeaStoreResponse` |  |
| ikea | `ikea.stores` | `ikea-stores` | `GET /ikea/stores` | `country` (query String)<br>`language` (query String) | `ApiKeyAuth` | `IkeaStoresResponse` |  |
| ikea | `ikea.suggest` | `ikea-suggest` | `GET /ikea/suggest` | `q` (query String required)<br>`country` (query String)<br>`language` (query String)<br>`size` (query i64) | `ApiKeyAuth` | `IkeaSuggestResponse` |  |
