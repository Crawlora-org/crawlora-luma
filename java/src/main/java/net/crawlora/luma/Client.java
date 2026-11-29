package net.crawlora.luma;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Luma endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 13;
    public static final List<String> OPERATION_IDS = List.of(
            "luma-calendar",
            "luma-calendar-events",
            "luma-categories",
            "luma-category",
            "luma-category-events",
            "luma-discover",
            "luma-event",
            "luma-place",
            "luma-place-calendars",
            "luma-place-events",
            "luma-places",
            "luma-user",
            "luma-user-events"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("luma-calendar", new Operation("luma-calendar", "GET", "/luma/calendar", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("luma-calendar-events", new Operation("luma-calendar-events", "GET", "/luma/calendar-events", Map.ofEntries(Map.entry("calendar_api_id", new Param("calendar_api_id", "query", true, "string", List.of(), "csv")), Map.entry("period", new Param("period", "query", false, "string", List.of("future", "past", "specific"), "csv")), Map.entry("after", new Param("after", "query", false, "string", List.of(), "csv")), Map.entry("before", new Param("before", "query", false, "string", List.of(), "csv")), Map.entry("pagination_limit", new Param("pagination_limit", "query", false, "integer", List.of(), "csv")), Map.entry("pagination_cursor", new Param("pagination_cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("luma-categories", new Operation("luma-categories", "GET", "/luma/categories", Map.of(), List.of("application/json")));
        operations.put("luma-category", new Operation("luma-category", "GET", "/luma/category", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of("family", "books", "games", "tech", "food", "ai", "running", "arts", "climate", "fitness", "wellness", "crypto"), "csv"))), List.of("application/json")));
        operations.put("luma-category-events", new Operation("luma-category-events", "GET", "/luma/category-events", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of("family", "books", "games", "tech", "food", "ai", "running", "arts", "climate", "fitness", "wellness", "crypto"), "csv")), Map.entry("query", new Param("query", "query", false, "string", List.of(), "csv")), Map.entry("pagination_limit", new Param("pagination_limit", "query", false, "integer", List.of(), "csv")), Map.entry("pagination_cursor", new Param("pagination_cursor", "query", false, "string", List.of(), "csv")), Map.entry("latitude", new Param("latitude", "query", false, "number", List.of(), "csv")), Map.entry("longitude", new Param("longitude", "query", false, "number", List.of(), "csv"))), List.of("application/json")));
        operations.put("luma-discover", new Operation("luma-discover", "GET", "/luma/discover", Map.ofEntries(Map.entry("latitude", new Param("latitude", "query", true, "number", List.of(), "csv")), Map.entry("longitude", new Param("longitude", "query", true, "number", List.of(), "csv"))), List.of("application/json")));
        operations.put("luma-event", new Operation("luma-event", "GET", "/luma/event", Map.ofEntries(Map.entry("event_api_id", new Param("event_api_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("luma-place", new Operation("luma-place", "GET", "/luma/place", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("luma-place-calendars", new Operation("luma-place-calendars", "GET", "/luma/place-calendars", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("luma-place-events", new Operation("luma-place-events", "GET", "/luma/place-events", Map.ofEntries(Map.entry("place_slug", new Param("place_slug", "query", true, "string", List.of(), "csv")), Map.entry("query", new Param("query", "query", false, "string", List.of(), "csv")), Map.entry("pagination_limit", new Param("pagination_limit", "query", false, "integer", List.of(), "csv")), Map.entry("pagination_cursor", new Param("pagination_cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("luma-places", new Operation("luma-places", "GET", "/luma/places", Map.ofEntries(Map.entry("latitude", new Param("latitude", "query", false, "number", List.of(), "csv")), Map.entry("longitude", new Param("longitude", "query", false, "number", List.of(), "csv"))), List.of("application/json")));
        operations.put("luma-user", new Operation("luma-user", "GET", "/luma/user", Map.ofEntries(Map.entry("user", new Param("user", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("luma-user-events", new Operation("luma-user-events", "GET", "/luma/user-events", Map.ofEntries(Map.entry("user", new Param("user", "query", true, "string", List.of(), "csv")), Map.entry("period", new Param("period", "query", false, "string", List.of("future", "past"), "csv")), Map.entry("pagination_limit", new Param("pagination_limit", "query", false, "integer", List.of(), "csv")), Map.entry("pagination_cursor", new Param("pagination_cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Luma operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object calendar(Map<String, ?> params) { return request("luma-calendar", params); }
    public Object calendarEvents(Map<String, ?> params) { return request("luma-calendar-events", params); }
    public Object categories(Map<String, ?> params) { return request("luma-categories", params); }
    public Object category(Map<String, ?> params) { return request("luma-category", params); }
    public Object categoryEvents(Map<String, ?> params) { return request("luma-category-events", params); }
    public Object discover(Map<String, ?> params) { return request("luma-discover", params); }
    public Object event(Map<String, ?> params) { return request("luma-event", params); }
    public Object place(Map<String, ?> params) { return request("luma-place", params); }
    public Object placeCalendars(Map<String, ?> params) { return request("luma-place-calendars", params); }
    public Object placeEvents(Map<String, ?> params) { return request("luma-place-events", params); }
    public Object places(Map<String, ?> params) { return request("luma-places", params); }
    public Object user(Map<String, ?> params) { return request("luma-user", params); }
    public Object userEvents(Map<String, ?> params) { return request("luma-user-events", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
