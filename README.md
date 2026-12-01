# Luma clients for Crawlora

Official Crawlora client packages for the hosted Luma API. Access 13 API endpoints covering public event, calendar, category, and place discovery from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Luma locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Luma or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/luma`](javascript/README.md)
- Python: [`crawlora-luma`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-luma`](go.mod)
- Ruby: [`crawlora-luma`](ruby/README.md)
- Java: [`net.crawlora:crawlora-luma:0.3.0`](java/README.md)
- PHP: [`crawlora/luma`](php/README.md)
- Rust: [`crawlora-luma`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 13 selected public Luma API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
