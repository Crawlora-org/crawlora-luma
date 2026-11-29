# Luma API endpoint reference and client usage

This reference lists all 13 public Luma API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/luma`, `crawlora-luma`, and `crawlora-luma` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Luma locally; Crawlora is independent from and not endorsed by Luma or its owners.

The package tracks the public API contract revision `sha256:1bd4a5a5016d82f4e03982650091822d9fd32cb21ffb925df507fba88b609922` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `luma`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `calendar` | `calendar` | `luma.calendar` | `GET /luma/calendar` | `slug` (query, required) | Get a public Luma calendar |
| `calendarEvents` | `calendar_events` | `luma.calendar_events` | `GET /luma/calendar-events` | `calendar_api_id` (query, required), `period` (query, optional; values: `future`, `past`, `specific`), `after` (query, optional), `before` (query, optional), `pagination_limit` (query, optional), `pagination_cursor` (query, optional) | List events for a public Luma calendar |
| `categories` | `categories` | `luma.categories` | `GET /luma/categories` | — | List Luma event categories |
| `category` | `category` | `luma.category` | `GET /luma/category` | `slug` (query, required; values: `family`, `books`, `games`, `tech`, `food`, `ai`, `running`, `arts`, `climate`, `fitness`, `wellness`, `crypto`) | Get a Luma event category |
| `categoryEvents` | `category_events` | `luma.category_events` | `GET /luma/category-events` | `slug` (query, required; values: `family`, `books`, `games`, `tech`, `food`, `ai`, `running`, `arts`, `climate`, `fitness`, `wellness`, `crypto`), `query` (query, optional), `pagination_limit` (query, optional), `pagination_cursor` (query, optional), `latitude` (query, optional), `longitude` (query, optional) | List and search events in a Luma category |
| `discover` | `discover` | `luma.discover` | `GET /luma/discover` | `latitude` (query, required), `longitude` (query, required) | Get Luma's discovery page for a location |
| `event` | `event` | `luma.event` | `GET /luma/event` | `event_api_id` (query, required) | Get a public Luma event |
| `place` | `place` | `luma.place` | `GET /luma/place` | `slug` (query, required) | Get a Luma place |
| `placeCalendars` | `place_calendars` | `luma.place_calendars` | `GET /luma/place-calendars` | `slug` (query, required) | List public calendars for a Luma place |
| `placeEvents` | `place_events` | `luma.place_events` | `GET /luma/place-events` | `place_slug` (query, required), `query` (query, optional), `pagination_limit` (query, optional), `pagination_cursor` (query, optional) | List and search public events for a Luma place |
| `places` | `places` | `luma.places` | `GET /luma/places` | `latitude` (query, optional), `longitude` (query, optional) | List Luma places |
| `user` | `user` | `luma.user` | `GET /luma/user` | `user` (query, required) | Get a public Luma user profile |
| `userEvents` | `user_events` | `luma.user_events` | `GET /luma/user-events` | `user` (query, required), `period` (query, optional; values: `future`, `past`), `pagination_limit` (query, optional), `pagination_cursor` (query, optional) | List the public events a Luma user hosts |

## Client forms

- JavaScript: import `LumaClient` (also exported as `Client`) from `@crawlora-org/luma`; use `new LumaClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `LumaClient` (also exported as `Client`) from `crawlora_luma`; use `with LumaClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncLumaClient`, used with `async with` and `await`.
- Rust: add `crawlora-luma` with Cargo; import `Client` and the generated operation parameter struct, then call `client.luma.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-luma/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
