# Crawlora Luma API client for PHP (`crawlora/luma`)

This PHP package calls Crawlora's hosted Luma API at `https://api.crawlora.net/api/v1`. It exposes 13 endpoints covering public event, calendar, category, and place discovery. It does not call or scrape Luma directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-php-pricing)

## Install

```sh
composer require crawlora/luma
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Luma\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("luma-calendar", ['slug' => 'sample']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 13 API operations.

## Supported Luma API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-luma/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-luma). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-luma/blob/main/docs/usage.md).
