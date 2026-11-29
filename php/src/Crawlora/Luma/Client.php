<?php

declare(strict_types=1);

namespace Crawlora\Luma;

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

    public const PLATFORM = 'luma';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 13;
    public const OPERATION_IDS = ["luma-calendar", "luma-calendar-events", "luma-categories", "luma-category", "luma-category-events", "luma-discover", "luma-event", "luma-place", "luma-place-calendars", "luma-place-events", "luma-places", "luma-user", "luma-user-events"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"luma-calendar": {"bodyParam": null, "bodyRequired": false, "id": "luma-calendar", "method": "GET", "params": [{"description": "Public Luma calendar slug, such as philosophy", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "philosophy"}], "path": "/luma/calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "luma-calendar-events": {"bodyParam": null, "bodyRequired": false, "id": "luma-calendar-events", "method": "GET", "params": [{"description": "Calendar API id from luma-place-calendars", "in": "query", "name": "calendar_api_id", "required": true, "type": "string", "x-example": "cal-dGP82mVkrg1FRmr"}, {"default": "future", "description": "Calendar event period", "enum": ["future", "past", "specific"], "in": "query", "name": "period", "type": "string"}, {"description": "RFC3339 start time; required for period=specific", "format": "date-time", "in": "query", "name": "after", "type": "string"}, {"description": "RFC3339 end time; required for period=specific", "format": "date-time", "in": "query", "name": "before", "type": "string"}, {"default": 20, "description": "Page size; 0 returns all entries in the selected period", "in": "query", "minimum": 0, "name": "pagination_limit", "type": "integer"}, {"description": "Opaque cursor returned by Luma", "in": "query", "name": "pagination_cursor", "type": "string"}], "path": "/luma/calendar-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "calendar_api_id", "required": true, "type": "string"}, {"enum": ["future", "past", "specific"], "in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "after", "type": "string"}, {"in": "query", "name": "before", "type": "string"}, {"in": "query", "name": "pagination_limit", "type": "integer"}, {"in": "query", "name": "pagination_cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "luma-categories": {"bodyParam": null, "bodyRequired": false, "id": "luma-categories", "method": "GET", "params": [], "path": "/luma/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "luma-category": {"bodyParam": null, "bodyRequired": false, "id": "luma-category", "method": "GET", "params": [{"description": "Luma category slug", "enum": ["family", "books", "games", "tech", "food", "ai", "running", "arts", "climate", "fitness", "wellness", "crypto"], "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "tech"}], "path": "/luma/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["family", "books", "games", "tech", "food", "ai", "running", "arts", "climate", "fitness", "wellness", "crypto"], "in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "luma-category-events": {"bodyParam": null, "bodyRequired": false, "id": "luma-category-events", "method": "GET", "params": [{"description": "Luma category slug", "enum": ["family", "books", "games", "tech", "food", "ai", "running", "arts", "climate", "fitness", "wellness", "crypto"], "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "tech"}, {"description": "Luma event search text", "in": "query", "name": "query", "type": "string"}, {"default": 25, "description": "Page size; Luma returns at most 50 entries", "in": "query", "minimum": 0, "name": "pagination_limit", "type": "integer"}, {"description": "Opaque cursor returned by Luma", "in": "query", "name": "pagination_cursor", "type": "string"}, {"description": "Optional latitude used by Luma's nearby category feed", "in": "query", "maximum": 90, "minimum": -90, "name": "latitude", "type": "number"}, {"description": "Optional longitude used by Luma's nearby category feed", "in": "query", "maximum": 180, "minimum": -180, "name": "longitude", "type": "number"}], "path": "/luma/category-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["family", "books", "games", "tech", "food", "ai", "running", "arts", "climate", "fitness", "wellness", "crypto"], "in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "pagination_limit", "type": "integer"}, {"in": "query", "name": "pagination_cursor", "type": "string"}, {"in": "query", "name": "latitude", "type": "number"}, {"in": "query", "name": "longitude", "type": "number"}], "security": ["ApiKeyAuth"]}, "luma-discover": {"bodyParam": null, "bodyRequired": false, "id": "luma-discover", "method": "GET", "params": [{"description": "Latitude of the point to discover around", "in": "query", "maximum": 90, "minimum": -90, "name": "latitude", "required": true, "type": "number", "x-example": 40.7128}, {"description": "Longitude of the point to discover around", "in": "query", "maximum": 180, "minimum": -180, "name": "longitude", "required": true, "type": "number", "x-example": -74.006}], "path": "/luma/discover", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "latitude", "required": true, "type": "number"}, {"in": "query", "name": "longitude", "required": true, "type": "number"}], "security": ["ApiKeyAuth"]}, "luma-event": {"bodyParam": null, "bodyRequired": false, "id": "luma-event", "method": "GET", "params": [{"description": "Public Luma event id returned by an event feed", "in": "query", "name": "event_api_id", "required": true, "type": "string", "x-example": "evt-Haahe4AP6d6qVEg"}], "path": "/luma/event", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_api_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "luma-place": {"bodyParam": null, "bodyRequired": false, "id": "luma-place", "method": "GET", "params": [{"description": "Luma place page slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "nyc"}], "path": "/luma/place", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "luma-place-calendars": {"bodyParam": null, "bodyRequired": false, "id": "luma-place-calendars", "method": "GET", "params": [{"description": "Luma place page slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "nyc"}], "path": "/luma/place-calendars", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "luma-place-events": {"bodyParam": null, "bodyRequired": false, "id": "luma-place-events", "method": "GET", "params": [{"description": "Luma place page slug", "in": "query", "name": "place_slug", "required": true, "type": "string", "x-example": "nyc"}, {"description": "Luma event search text", "in": "query", "name": "query", "type": "string"}, {"default": 25, "description": "Page size; Luma returns at most 50 entries", "in": "query", "minimum": 0, "name": "pagination_limit", "type": "integer"}, {"description": "Opaque cursor returned by Luma", "in": "query", "name": "pagination_cursor", "type": "string"}], "path": "/luma/place-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "place_slug", "required": true, "type": "string"}, {"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "pagination_limit", "type": "integer"}, {"in": "query", "name": "pagination_cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "luma-places": {"bodyParam": null, "bodyRequired": false, "id": "luma-places", "method": "GET", "params": [{"description": "Latitude to order places by distance; requires longitude", "in": "query", "maximum": 90, "minimum": -90, "name": "latitude", "type": "number", "x-example": 40.7128}, {"description": "Longitude to order places by distance; requires latitude", "in": "query", "maximum": 180, "minimum": -180, "name": "longitude", "type": "number", "x-example": -74.006}], "path": "/luma/places", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "latitude", "type": "number"}, {"in": "query", "name": "longitude", "type": "number"}], "security": ["ApiKeyAuth"]}, "luma-user": {"bodyParam": null, "bodyRequired": false, "id": "luma-user", "method": "GET", "params": [{"description": "User api id (usr-...) from a host, featured guest or user_api_id, or a username", "in": "query", "name": "user", "required": true, "type": "string", "x-example": "usr-xXuJUE648gOLmZs"}], "path": "/luma/user", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "user", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "luma-user-events": {"bodyParam": null, "bodyRequired": false, "id": "luma-user-events", "method": "GET", "params": [{"description": "User api id (usr-...) from a host or user_api_id", "in": "query", "name": "user", "required": true, "type": "string", "x-example": "usr-xXuJUE648gOLmZs"}, {"description": "Which hosted events to list", "enum": ["future", "past"], "in": "query", "name": "period", "type": "string", "x-example": "past"}, {"description": "Events per page, 1 to 50", "in": "query", "maximum": 50, "minimum": 1, "name": "pagination_limit", "type": "integer", "x-example": 20}, {"description": "Opaque cursor from a previous response's next_cursor", "in": "query", "name": "pagination_cursor", "type": "string"}], "path": "/luma/user-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "user", "required": true, "type": "string"}, {"enum": ["future", "past"], "in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "pagination_limit", "type": "integer"}, {"in": "query", "name": "pagination_cursor", "type": "string"}], "security": ["ApiKeyAuth"]}}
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
            'User-Agent: crawlora-luma-php/0.1.0',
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

    public function calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("luma-calendar", $params, $responseType);
    }
    public function calendar_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("luma-calendar-events", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("luma-categories", $params, $responseType);
    }
    public function category(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("luma-category", $params, $responseType);
    }
    public function category_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("luma-category-events", $params, $responseType);
    }
    public function discover(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("luma-discover", $params, $responseType);
    }
    public function event(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("luma-event", $params, $responseType);
    }
    public function place(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("luma-place", $params, $responseType);
    }
    public function place_calendars(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("luma-place-calendars", $params, $responseType);
    }
    public function place_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("luma-place-events", $params, $responseType);
    }
    public function places(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("luma-places", $params, $responseType);
    }
    public function user(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("luma-user", $params, $responseType);
    }
    public function user_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("luma-user-events", $params, $responseType);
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
