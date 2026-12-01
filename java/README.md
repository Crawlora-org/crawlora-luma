# Crawlora Luma API client for Java

The official Java client for Crawlora's hosted Luma API. It exposes 13 endpoints covering public event, calendar, category, and place discovery. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-luma</artifactId>
  <version>0.3.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-java-console) to get an API key.

```java
import net.crawlora.luma.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.calendar(Map.ofEntries(Map.entry("slug", "sample")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Luma API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-luma/blob/main/docs/usage.md) also lists parameters and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/luma/calendar` | `luma-calendar` | Get a public Luma calendar |
| `GET` | `/luma/calendar-events` | `luma-calendar-events` | List events for a public Luma calendar |
| `GET` | `/luma/categories` | `luma-categories` | List Luma event categories |
| `GET` | `/luma/category` | `luma-category` | Get a Luma event category |
| `GET` | `/luma/category-events` | `luma-category-events` | List and search events in a Luma category |
| `GET` | `/luma/discover` | `luma-discover` | Get Luma's discovery page for a location |
| `GET` | `/luma/event` | `luma-event` | Get a public Luma event |
| `GET` | `/luma/place` | `luma-place` | Get a Luma place |
| `GET` | `/luma/place-calendars` | `luma-place-calendars` | List public calendars for a Luma place |
| `GET` | `/luma/place-events` | `luma-place-events` | List and search public events for a Luma place |
| `GET` | `/luma/places` | `luma-places` | List Luma places |
| `GET` | `/luma/user` | `luma-user` | Get a public Luma user profile |
| `GET` | `/luma/user-events` | `luma-user-events` | List the public events a Luma user hosts |

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-luma)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-java-api-docs)
