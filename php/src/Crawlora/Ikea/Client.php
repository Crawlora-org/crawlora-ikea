<?php

declare(strict_types=1);

namespace Crawlora\Ikea;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'ikea';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 9;
    public const OPERATION_IDS = ["ikea-availability", "ikea-categories", "ikea-category", "ikea-product", "ikea-reviews", "ikea-search", "ikea-store", "ikea-stores", "ikea-suggest"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"ikea-availability": {"bodyParam": null, "bodyRequired": false, "id": "ikea-availability", "method": "GET", "params": [{"description": "IKEA item number", "in": "query", "name": "item_no", "required": true, "type": "string", "x-example": "80213074"}, {"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}], "path": "/ikea/availability", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "item_no", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "ikea-categories": {"bodyParam": null, "bodyRequired": false, "id": "ikea-categories", "method": "GET", "params": [{"description": "Case-insensitive substring filter on category name", "in": "query", "name": "q", "type": "string", "x-example": "desk"}, {"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}, {"default": "en", "description": "Lowercase 2-letter IKEA site language code", "in": "query", "name": "language", "type": "string"}, {"default": 1, "description": "1-based page number", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": 100, "description": "Result count per page (1-1000)", "in": "query", "maximum": 1000, "minimum": 1, "name": "page_size", "type": "integer"}], "path": "/ikea/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "ikea-category": {"bodyParam": null, "bodyRequired": false, "id": "ikea-category", "method": "GET", "params": [{"description": "IKEA category key", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "20649"}, {"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}, {"default": "en", "description": "Lowercase 2-letter IKEA site language code", "in": "query", "name": "language", "type": "string"}, {"default": 0, "description": "Zero-based result offset", "in": "query", "maximum": 9999, "minimum": 0, "name": "offset", "type": "integer"}, {"default": 24, "description": "Result count (1-100)", "in": "query", "maximum": 100, "minimum": 1, "name": "size", "type": "integer"}, {"default": "relevance", "description": "Result order", "enum": ["relevance", "price-low", "price-high", "newest", "rating", "name", "popular", "width", "height", "depth", "length"], "in": "query", "name": "sort", "type": "string"}], "path": "/ikea/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "size", "type": "integer"}, {"enum": ["relevance", "price-low", "price-high", "newest", "rating", "name", "popular", "width", "height", "depth", "length"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "ikea-product": {"bodyParam": null, "bodyRequired": false, "id": "ikea-product", "method": "GET", "params": [{"description": "IKEA item number", "in": "query", "name": "item_no", "required": true, "type": "string", "x-example": "80213074"}, {"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}, {"default": "en", "description": "Lowercase 2-letter IKEA site language code", "in": "query", "name": "language", "type": "string"}], "path": "/ikea/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "item_no", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "ikea-reviews": {"bodyParam": null, "bodyRequired": false, "id": "ikea-reviews", "method": "GET", "params": [{"description": "IKEA item number", "in": "query", "name": "item_no", "required": true, "type": "string", "x-example": "80213074"}, {"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}, {"default": "en", "description": "Lowercase 2-letter IKEA site language code", "in": "query", "name": "language", "type": "string"}], "path": "/ikea/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "item_no", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "ikea-search": {"bodyParam": null, "bodyRequired": false, "id": "ikea-search", "method": "GET", "params": [{"description": "Free-text product search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "desk"}, {"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}, {"default": "en", "description": "Lowercase 2-letter IKEA site language code", "in": "query", "name": "language", "type": "string"}, {"default": 24, "description": "Result count (1-100)", "in": "query", "maximum": 100, "minimum": 1, "name": "size", "type": "integer"}], "path": "/ikea/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "ikea-store": {"bodyParam": null, "bodyRequired": false, "id": "ikea-store", "method": "GET", "params": [{"description": "IKEA store URL slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "burbank"}, {"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}, {"default": "en", "description": "Lowercase 2-letter IKEA site language code", "in": "query", "name": "language", "type": "string"}], "path": "/ikea/store", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "ikea-stores": {"bodyParam": null, "bodyRequired": false, "id": "ikea-stores", "method": "GET", "params": [{"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}, {"default": "en", "description": "Lowercase 2-letter IKEA site language code", "in": "query", "name": "language", "type": "string"}], "path": "/ikea/stores", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "ikea-suggest": {"bodyParam": null, "bodyRequired": false, "id": "ikea-suggest", "method": "GET", "params": [{"description": "Partial or full search term", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "des"}, {"default": "us", "description": "Lowercase 2-letter IKEA site country code", "in": "query", "name": "country", "type": "string"}, {"default": "en", "description": "Lowercase 2-letter IKEA site language code", "in": "query", "name": "language", "type": "string"}, {"default": 5, "description": "Top-product count (1-20)", "in": "query", "maximum": 20, "minimum": 1, "name": "size", "type": "integer"}], "path": "/ikea/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "size", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-ikea-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function availability(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ikea-availability", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ikea-categories", $params, $responseType);
    }
    public function category(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ikea-category", $params, $responseType);
    }
    public function product(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ikea-product", $params, $responseType);
    }
    public function reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ikea-reviews", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ikea-search", $params, $responseType);
    }
    public function store(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ikea-store", $params, $responseType);
    }
    public function stores(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ikea-stores", $params, $responseType);
    }
    public function suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ikea-suggest", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
