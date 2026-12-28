# Crawlora IKEA JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `9`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ikea | `ikea.availability` | `ikea-availability` | `GET /ikea/availability` | `item_no` (query string required)<br>`country` (query string) | `ApiKeyAuth` | `IkeaAvailabilityResponse` |  |
| ikea | `ikea.categories` | `ikea-categories` | `GET /ikea/categories` | `q` (query string)<br>`country` (query string)<br>`language` (query string)<br>`page` (query number)<br>`page_size` (query number) | `ApiKeyAuth` | `IkeaCategoriesResponse` |  |
| ikea | `ikea.category` | `ikea-category` | `GET /ikea/category` | `category` (query string required)<br>`country` (query string)<br>`language` (query string)<br>`offset` (query number)<br>`size` (query number)<br>`sort` (query "relevance" \| "price-low" \| "price-high" \| "newest" \| "rating" \| "name" \| "popular" \| "width" \| "height" \| "depth" \| "length") | `ApiKeyAuth` | `IkeaCategoryResponse` |  |
| ikea | `ikea.product` | `ikea-product` | `GET /ikea/product` | `item_no` (query string required)<br>`country` (query string)<br>`language` (query string) | `ApiKeyAuth` | `IkeaProductResponse` |  |
| ikea | `ikea.reviews` | `ikea-reviews` | `GET /ikea/reviews` | `item_no` (query string required)<br>`country` (query string)<br>`language` (query string) | `ApiKeyAuth` | `IkeaReviewsResponse` |  |
| ikea | `ikea.search` | `ikea-search` | `GET /ikea/search` | `q` (query string required)<br>`country` (query string)<br>`language` (query string)<br>`size` (query number) | `ApiKeyAuth` | `IkeaSearchResponse` |  |
| ikea | `ikea.store` | `ikea-store` | `GET /ikea/store` | `slug` (query string required)<br>`country` (query string)<br>`language` (query string) | `ApiKeyAuth` | `IkeaStoreResponse` |  |
| ikea | `ikea.stores` | `ikea-stores` | `GET /ikea/stores` | `country` (query string)<br>`language` (query string) | `ApiKeyAuth` | `IkeaStoresResponse` |  |
| ikea | `ikea.suggest` | `ikea-suggest` | `GET /ikea/suggest` | `q` (query string required)<br>`country` (query string)<br>`language` (query string)<br>`size` (query number) | `ApiKeyAuth` | `IkeaSuggestResponse` |  |
