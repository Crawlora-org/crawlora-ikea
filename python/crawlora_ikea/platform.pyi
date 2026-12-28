from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelIkeaSuggestResponseDoc = TypedDict('ModelIkeaSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIkeaSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIkeaSuggestResponse = TypedDict('ModelIkeaSuggestResponse', {
    'count': NotRequired[int],
    'country': NotRequired[str],
    'fetched_at': NotRequired[str],
    'language': NotRequired[str],
    'products': NotRequired[list[ModelIkeaProductSummary]],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'suggestions': NotRequired[list[ModelIkeaRelatedSearch]],
}, total=False)

ModelIkeaRelatedSearch = TypedDict('ModelIkeaRelatedSearch', {
    'count': NotRequired[int],
    'text': NotRequired[str],
}, total=False)

ModelIkeaProductSummary = TypedDict('ModelIkeaProductSummary', {
    'colors': NotRequired[list[ModelIkeaColor]],
    'extras': NotRequired[dict[str, Any]],
    'filter_class': NotRequired[str],
    'image_url': NotRequired[str],
    'item_no': NotRequired[str],
    'measure_text': NotRequired[str],
    'name': NotRequired[str],
    'price': NotRequired[ModelIkeaPrice],
    'product_url': NotRequired[str],
    'rating': NotRequired[ModelIkeaRating],
    'type_name': NotRequired[str],
    'valid_design': NotRequired[str],
    'variant_count': NotRequired[int],
    'variants': NotRequired[list[ModelIkeaVariant]],
}, total=False)

ModelIkeaVariant = TypedDict('ModelIkeaVariant', {
    'extras': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'item_no': NotRequired[str],
    'name': NotRequired[str],
    'price': NotRequired[ModelIkeaPrice],
    'product_url': NotRequired[str],
    'rating': NotRequired[ModelIkeaRating],
    'type_name': NotRequired[str],
    'valid_design': NotRequired[str],
}, total=False)

ModelIkeaRating = TypedDict('ModelIkeaRating', {
    'count': NotRequired[int],
    'value': NotRequired[float],
}, total=False)

ModelIkeaPrice = TypedDict('ModelIkeaPrice', {
    'currency_code': NotRequired[str],
    'current': NotRequired[float],
    'discount_amount': NotRequired[float],
    'discount_percentage': NotRequired[float],
    'formatted': NotRequired[str],
    'previous': NotRequired[float],
    'previous_formatted': NotRequired[str],
    'tag': NotRequired[str],
    'tag_text': NotRequired[str],
    'valid_from': NotRequired[str],
    'valid_to': NotRequired[str],
}, total=False)

ModelIkeaColor = TypedDict('ModelIkeaColor', {
    'hex': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelIkeaStoresResponseDoc = TypedDict('ModelIkeaStoresResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIkeaStoresResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIkeaStoresResponse = TypedDict('ModelIkeaStoresResponse', {
    'count': NotRequired[int],
    'country': NotRequired[str],
    'fetched_at': NotRequired[str],
    'language': NotRequired[str],
    'source_url': NotRequired[str],
    'stores': NotRequired[list[ModelIkeaStoreRef]],
}, total=False)

ModelIkeaStoreRef = TypedDict('ModelIkeaStoreRef', {
    'location_type': NotRequired[str],
    'name': NotRequired[str],
    'region': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelIkeaStoreResponseDoc = TypedDict('ModelIkeaStoreResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIkeaStoreResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIkeaStoreResponse = TypedDict('ModelIkeaStoreResponse', {
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'store': NotRequired[ModelIkeaStoreAndDetail],
}, total=False)

ModelIkeaStoreAndDetail = TypedDict('ModelIkeaStoreAndDetail', {
    'address': NotRequired[ModelIkeaStoreAddress],
    'geo': NotRequired[ModelIkeaStoreGeo],
    'hours': NotRequired[list[ModelIkeaStoreHours]],
    'location_type': NotRequired[str],
    'name': NotRequired[str],
    'price_range': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelIkeaStoreHours = TypedDict('ModelIkeaStoreHours', {
    'closes': NotRequired[str],
    'days': NotRequired[list[str]],
    'opens': NotRequired[str],
}, total=False)

ModelIkeaStoreGeo = TypedDict('ModelIkeaStoreGeo', {
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
}, total=False)

ModelIkeaStoreAddress = TypedDict('ModelIkeaStoreAddress', {
    'city': NotRequired[str],
    'country': NotRequired[str],
    'postal_code': NotRequired[str],
    'state': NotRequired[str],
    'street': NotRequired[str],
}, total=False)

ModelIkeaSearchResponseDoc = TypedDict('ModelIkeaSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIkeaSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIkeaSearchResponse = TypedDict('ModelIkeaSearchResponse', {
    'count': NotRequired[int],
    'country': NotRequired[str],
    'did_you_mean': NotRequired[list[str]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'language': NotRequired[str],
    'products': NotRequired[list[ModelIkeaProductSummary]],
    'query': NotRequired[str],
    'related_searches': NotRequired[list[ModelIkeaRelatedSearch]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelIkeaReviewsResponseDoc = TypedDict('ModelIkeaReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIkeaReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIkeaReviewsResponse = TypedDict('ModelIkeaReviewsResponse', {
    'average_rating': NotRequired[float],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'item_no': NotRequired[str],
    'rating_count': NotRequired[int],
    'reviews': NotRequired[list[ModelIkeaReview]],
    'source_url': NotRequired[str],
}, total=False)

ModelIkeaReview = TypedDict('ModelIkeaReview', {
    'author': NotRequired[str],
    'author_country': NotRequired[str],
    'rating': NotRequired[int],
    'text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelIkeaProductResponseDoc = TypedDict('ModelIkeaProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIkeaProductResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIkeaProductResponse = TypedDict('ModelIkeaProductResponse', {
    'fetched_at': NotRequired[str],
    'product': NotRequired[ModelIkeaProduct],
    'source_url': NotRequired[str],
}, total=False)

ModelIkeaProduct = TypedDict('ModelIkeaProduct', {
    'category_path': NotRequired[list[ModelIkeaCategoryRef]],
    'colors': NotRequired[list[ModelIkeaColor]],
    'extras': NotRequired[dict[str, Any]],
    'filter_class': NotRequired[str],
    'image_url': NotRequired[str],
    'images': NotRequired[list[ModelIkeaProductImage]],
    'item_no': NotRequired[str],
    'measure_text': NotRequired[str],
    'name': NotRequired[str],
    'price': NotRequired[ModelIkeaPrice],
    'product_url': NotRequired[str],
    'quick_facts': NotRequired[list[ModelIkeaQuickFact]],
    'rating': NotRequired[ModelIkeaRating],
    'type_name': NotRequired[str],
    'valid_design': NotRequired[str],
    'variant_count': NotRequired[int],
    'variants': NotRequired[list[ModelIkeaVariant]],
}, total=False)

ModelIkeaQuickFact = TypedDict('ModelIkeaQuickFact', {
    'name': NotRequired[str],
    'type_name': NotRequired[str],
}, total=False)

ModelIkeaProductImage = TypedDict('ModelIkeaProductImage', {
    'alt_text': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelIkeaCategoryRef = TypedDict('ModelIkeaCategoryRef', {
    'key': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelIkeaCategoryResponseDoc = TypedDict('ModelIkeaCategoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIkeaCategoryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIkeaCategoryResponse = TypedDict('ModelIkeaCategoryResponse', {
    'category_key': NotRequired[str],
    'category_name': NotRequired[str],
    'category_url': NotRequired[str],
    'count': NotRequired[int],
    'country': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'language': NotRequired[str],
    'offset': NotRequired[int],
    'products': NotRequired[list[ModelIkeaProductSummary]],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelIkeaCategoriesResponseDoc = TypedDict('ModelIkeaCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIkeaCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIkeaCategoriesResponse = TypedDict('ModelIkeaCategoriesResponse', {
    'categories': NotRequired[list[ModelIkeaCategoryEntry]],
    'country': NotRequired[str],
    'fetched_at': NotRequired[str],
    'has_next': NotRequired[bool],
    'language': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelIkeaCategoryEntry = TypedDict('ModelIkeaCategoryEntry', {
    'key': NotRequired[str],
    'level': NotRequired[int],
    'name': NotRequired[str],
    'parent_key': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelIkeaAvailabilityResponseDoc = TypedDict('ModelIkeaAvailabilityResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIkeaAvailabilityResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIkeaAvailabilityResponse = TypedDict('ModelIkeaAvailabilityResponse', {
    'available_for_click_collect': NotRequired[bool],
    'available_for_home_delivery': NotRequired[bool],
    'click_collect': NotRequired[ModelIkeaPickupAvailability],
    'country': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'home_delivery': NotRequired[ModelIkeaDeliveryAvailability],
    'item_no': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelIkeaDeliveryAvailability = TypedDict('ModelIkeaDeliveryAvailability', {
    'in_range': NotRequired[bool],
    'message_type': NotRequired[str],
    'updated_at': NotRequired[str],
}, total=False)

ModelIkeaPickupAvailability = TypedDict('ModelIkeaPickupAvailability', {
    'in_range': NotRequired[bool],
}, total=False)

IkeaAvailabilityResponse = ModelIkeaAvailabilityResponseDoc
IkeaAvailabilityParams = TypedDict('IkeaAvailabilityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'item_no': Required[str],
    'country': NotRequired[str],
}, total=False)

IkeaCategoriesResponse = ModelIkeaCategoriesResponseDoc
IkeaCategoriesParams = TypedDict('IkeaCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

IkeaCategoryResponse = ModelIkeaCategoryResponseDoc
IkeaCategoryParams = TypedDict('IkeaCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'offset': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'price-low', 'price-high', 'newest', 'rating', 'name', 'popular', 'width', 'height', 'depth', 'length']],
}, total=False)

IkeaProductResponse = ModelIkeaProductResponseDoc
IkeaProductParams = TypedDict('IkeaProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'item_no': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

IkeaReviewsResponse = ModelIkeaReviewsResponseDoc
IkeaReviewsParams = TypedDict('IkeaReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'item_no': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

IkeaSearchResponse = ModelIkeaSearchResponseDoc
IkeaSearchParams = TypedDict('IkeaSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

IkeaStoreResponse = ModelIkeaStoreResponseDoc
IkeaStoreParams = TypedDict('IkeaStoreParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

IkeaStoresResponse = ModelIkeaStoresResponseDoc
IkeaStoresParams = TypedDict('IkeaStoresParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

IkeaSuggestResponse = ModelIkeaSuggestResponseDoc
IkeaSuggestParams = TypedDict('IkeaSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

class IkeaGroup:
    @overload
    def availability(self, **params: Unpack[IkeaAvailabilityStreamParams]) -> BinaryIO: ...
    @overload
    def availability(self, **params: Unpack[IkeaAvailabilityTextResponseParams]) -> str: ...
    @overload
    def availability(self, **params: Unpack[IkeaAvailabilityDefaultParams]) -> IkeaAvailabilityResponse: ...
    @overload
    def categories(self, **params: Unpack[IkeaCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[IkeaCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[IkeaCategoriesDefaultParams]) -> IkeaCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[IkeaCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[IkeaCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[IkeaCategoryDefaultParams]) -> IkeaCategoryResponse: ...
    @overload
    def product(self, **params: Unpack[IkeaProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[IkeaProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[IkeaProductDefaultParams]) -> IkeaProductResponse: ...
    @overload
    def reviews(self, **params: Unpack[IkeaReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[IkeaReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[IkeaReviewsDefaultParams]) -> IkeaReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[IkeaSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[IkeaSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[IkeaSearchDefaultParams]) -> IkeaSearchResponse: ...
    @overload
    def store(self, **params: Unpack[IkeaStoreStreamParams]) -> BinaryIO: ...
    @overload
    def store(self, **params: Unpack[IkeaStoreTextResponseParams]) -> str: ...
    @overload
    def store(self, **params: Unpack[IkeaStoreDefaultParams]) -> IkeaStoreResponse: ...
    @overload
    def stores(self, **params: Unpack[IkeaStoresStreamParams]) -> BinaryIO: ...
    @overload
    def stores(self, **params: Unpack[IkeaStoresTextResponseParams]) -> str: ...
    @overload
    def stores(self, **params: Unpack[IkeaStoresDefaultParams]) -> IkeaStoresResponse: ...
    @overload
    def suggest(self, **params: Unpack[IkeaSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[IkeaSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[IkeaSuggestDefaultParams]) -> IkeaSuggestResponse: ...

OperationId = Literal[
    'ikea-availability',
    'ikea-categories',
    'ikea-category',
    'ikea-product',
    'ikea-reviews',
    'ikea-search',
    'ikea-store',
    'ikea-stores',
    'ikea-suggest',
]

class CrawloraClient:
    ikea: IkeaGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ikea-availability'],
        params: IkeaAvailabilityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaAvailabilityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ikea-categories'],
        params: IkeaCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ikea-category'],
        params: IkeaCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ikea-product'],
        params: IkeaProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ikea-reviews'],
        params: IkeaReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ikea-search'],
        params: IkeaSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ikea-store'],
        params: IkeaStoreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaStoreResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ikea-stores'],
        params: IkeaStoresParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaStoresResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ikea-suggest'],
        params: IkeaSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['ikea-availability'],
        params: IkeaAvailabilityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaAvailabilityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ikea-categories'],
        params: IkeaCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ikea-category'],
        params: IkeaCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ikea-product'],
        params: IkeaProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ikea-reviews'],
        params: IkeaReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ikea-search'],
        params: IkeaSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ikea-store'],
        params: IkeaStoreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaStoreResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ikea-stores'],
        params: IkeaStoresParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaStoresResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ikea-suggest'],
        params: IkeaSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> IkeaSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class IKEAClient(CrawloraClient):
    def __enter__(self) -> IKEAClient: ...
    @overload
    def availability(self, **params: Unpack[IkeaAvailabilityStreamParams]) -> BinaryIO: ...
    @overload
    def availability(self, **params: Unpack[IkeaAvailabilityTextResponseParams]) -> str: ...
    @overload
    def availability(self, **params: Unpack[IkeaAvailabilityDefaultParams]) -> IkeaAvailabilityResponse: ...
    @overload
    def categories(self, **params: Unpack[IkeaCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[IkeaCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[IkeaCategoriesDefaultParams]) -> IkeaCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[IkeaCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[IkeaCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[IkeaCategoryDefaultParams]) -> IkeaCategoryResponse: ...
    @overload
    def product(self, **params: Unpack[IkeaProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[IkeaProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[IkeaProductDefaultParams]) -> IkeaProductResponse: ...
    @overload
    def reviews(self, **params: Unpack[IkeaReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[IkeaReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[IkeaReviewsDefaultParams]) -> IkeaReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[IkeaSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[IkeaSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[IkeaSearchDefaultParams]) -> IkeaSearchResponse: ...
    @overload
    def store(self, **params: Unpack[IkeaStoreStreamParams]) -> BinaryIO: ...
    @overload
    def store(self, **params: Unpack[IkeaStoreTextResponseParams]) -> str: ...
    @overload
    def store(self, **params: Unpack[IkeaStoreDefaultParams]) -> IkeaStoreResponse: ...
    @overload
    def stores(self, **params: Unpack[IkeaStoresStreamParams]) -> BinaryIO: ...
    @overload
    def stores(self, **params: Unpack[IkeaStoresTextResponseParams]) -> str: ...
    @overload
    def stores(self, **params: Unpack[IkeaStoresDefaultParams]) -> IkeaStoresResponse: ...
    @overload
    def suggest(self, **params: Unpack[IkeaSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[IkeaSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[IkeaSuggestDefaultParams]) -> IkeaSuggestResponse: ...

class AsyncIKEAClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncIKEAClient: ...
    ikea: _AsyncIkeaGroup
    @overload
    async def availability(self, **params: Unpack[IkeaAvailabilityStreamParams]) -> BinaryIO: ...
    @overload
    async def availability(self, **params: Unpack[IkeaAvailabilityTextResponseParams]) -> str: ...
    @overload
    async def availability(self, **params: Unpack[IkeaAvailabilityDefaultParams]) -> IkeaAvailabilityResponse: ...
    @overload
    async def categories(self, **params: Unpack[IkeaCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[IkeaCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[IkeaCategoriesDefaultParams]) -> IkeaCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[IkeaCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[IkeaCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[IkeaCategoryDefaultParams]) -> IkeaCategoryResponse: ...
    @overload
    async def product(self, **params: Unpack[IkeaProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[IkeaProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[IkeaProductDefaultParams]) -> IkeaProductResponse: ...
    @overload
    async def reviews(self, **params: Unpack[IkeaReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[IkeaReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[IkeaReviewsDefaultParams]) -> IkeaReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[IkeaSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[IkeaSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[IkeaSearchDefaultParams]) -> IkeaSearchResponse: ...
    @overload
    async def store(self, **params: Unpack[IkeaStoreStreamParams]) -> BinaryIO: ...
    @overload
    async def store(self, **params: Unpack[IkeaStoreTextResponseParams]) -> str: ...
    @overload
    async def store(self, **params: Unpack[IkeaStoreDefaultParams]) -> IkeaStoreResponse: ...
    @overload
    async def stores(self, **params: Unpack[IkeaStoresStreamParams]) -> BinaryIO: ...
    @overload
    async def stores(self, **params: Unpack[IkeaStoresTextResponseParams]) -> str: ...
    @overload
    async def stores(self, **params: Unpack[IkeaStoresDefaultParams]) -> IkeaStoresResponse: ...
    @overload
    async def suggest(self, **params: Unpack[IkeaSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[IkeaSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[IkeaSuggestDefaultParams]) -> IkeaSuggestResponse: ...

class _AsyncIkeaGroup:
    @overload
    async def availability(self, **params: Unpack[IkeaAvailabilityStreamParams]) -> BinaryIO: ...
    @overload
    async def availability(self, **params: Unpack[IkeaAvailabilityTextResponseParams]) -> str: ...
    @overload
    async def availability(self, **params: Unpack[IkeaAvailabilityDefaultParams]) -> IkeaAvailabilityResponse: ...
    @overload
    async def categories(self, **params: Unpack[IkeaCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[IkeaCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[IkeaCategoriesDefaultParams]) -> IkeaCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[IkeaCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[IkeaCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[IkeaCategoryDefaultParams]) -> IkeaCategoryResponse: ...
    @overload
    async def product(self, **params: Unpack[IkeaProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[IkeaProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[IkeaProductDefaultParams]) -> IkeaProductResponse: ...
    @overload
    async def reviews(self, **params: Unpack[IkeaReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[IkeaReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[IkeaReviewsDefaultParams]) -> IkeaReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[IkeaSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[IkeaSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[IkeaSearchDefaultParams]) -> IkeaSearchResponse: ...
    @overload
    async def store(self, **params: Unpack[IkeaStoreStreamParams]) -> BinaryIO: ...
    @overload
    async def store(self, **params: Unpack[IkeaStoreTextResponseParams]) -> str: ...
    @overload
    async def store(self, **params: Unpack[IkeaStoreDefaultParams]) -> IkeaStoreResponse: ...
    @overload
    async def stores(self, **params: Unpack[IkeaStoresStreamParams]) -> BinaryIO: ...
    @overload
    async def stores(self, **params: Unpack[IkeaStoresTextResponseParams]) -> str: ...
    @overload
    async def stores(self, **params: Unpack[IkeaStoresDefaultParams]) -> IkeaStoresResponse: ...
    @overload
    async def suggest(self, **params: Unpack[IkeaSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[IkeaSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[IkeaSuggestDefaultParams]) -> IkeaSuggestResponse: ...

IkeaAvailabilityDefaultParams = TypedDict('IkeaAvailabilityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'item_no': Required[str],
    'country': NotRequired[str],
}, total=False)

IkeaAvailabilityTextResponseParams = TypedDict('IkeaAvailabilityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'item_no': Required[str],
    'country': NotRequired[str],
}, total=False)

IkeaAvailabilityStreamParams = TypedDict('IkeaAvailabilityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'item_no': Required[str],
    'country': NotRequired[str],
}, total=False)

IkeaCategoriesDefaultParams = TypedDict('IkeaCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

IkeaCategoriesTextResponseParams = TypedDict('IkeaCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

IkeaCategoriesStreamParams = TypedDict('IkeaCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

IkeaCategoryDefaultParams = TypedDict('IkeaCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'offset': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'price-low', 'price-high', 'newest', 'rating', 'name', 'popular', 'width', 'height', 'depth', 'length']],
}, total=False)

IkeaCategoryTextResponseParams = TypedDict('IkeaCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'offset': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'price-low', 'price-high', 'newest', 'rating', 'name', 'popular', 'width', 'height', 'depth', 'length']],
}, total=False)

IkeaCategoryStreamParams = TypedDict('IkeaCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'offset': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'price-low', 'price-high', 'newest', 'rating', 'name', 'popular', 'width', 'height', 'depth', 'length']],
}, total=False)

IkeaProductDefaultParams = TypedDict('IkeaProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'item_no': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

IkeaProductTextResponseParams = TypedDict('IkeaProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'item_no': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

IkeaProductStreamParams = TypedDict('IkeaProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'item_no': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

IkeaReviewsDefaultParams = TypedDict('IkeaReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'item_no': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

IkeaReviewsTextResponseParams = TypedDict('IkeaReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'item_no': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

IkeaReviewsStreamParams = TypedDict('IkeaReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'item_no': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

IkeaSearchDefaultParams = TypedDict('IkeaSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

IkeaSearchTextResponseParams = TypedDict('IkeaSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

IkeaSearchStreamParams = TypedDict('IkeaSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

IkeaStoreDefaultParams = TypedDict('IkeaStoreDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

IkeaStoreTextResponseParams = TypedDict('IkeaStoreTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

IkeaStoreStreamParams = TypedDict('IkeaStoreStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

IkeaStoresDefaultParams = TypedDict('IkeaStoresDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

IkeaStoresTextResponseParams = TypedDict('IkeaStoresTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

IkeaStoresStreamParams = TypedDict('IkeaStoresStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': NotRequired[str],
    'language': NotRequired[str],
}, total=False)

IkeaSuggestDefaultParams = TypedDict('IkeaSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

IkeaSuggestTextResponseParams = TypedDict('IkeaSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

IkeaSuggestStreamParams = TypedDict('IkeaSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'country': NotRequired[str],
    'language': NotRequired[str],
    'size': NotRequired[int],
}, total=False)
