# Crawlora Luma JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `13`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| luma | `luma.calendar` | `luma-calendar` | `GET /luma/calendar` | `slug` (query string required) | `ApiKeyAuth` | `LumaCalendarResponse` |  |
| luma | `luma.calendarEvents` | `luma-calendar-events` | `GET /luma/calendar-events` | `calendar_api_id` (query string required)<br>`period` (query "future" \| "past" \| "specific")<br>`after` (query string)<br>`before` (query string)<br>`pagination_limit` (query number)<br>`pagination_cursor` (query string) | `ApiKeyAuth` | `LumaCalendarEventsResponse` |  |
| luma | `luma.categories` | `luma-categories` | `GET /luma/categories` | none | `ApiKeyAuth` | `LumaCategoriesResponse` |  |
| luma | `luma.category` | `luma-category` | `GET /luma/category` | `slug` (query "family" \| "books" \| "games" \| "tech" \| "food" \| "ai" \| "running" \| "arts" \| "climate" \| "fitness" \| "wellness" \| "crypto" required) | `ApiKeyAuth` | `LumaCategoryResponse` |  |
| luma | `luma.categoryEvents` | `luma-category-events` | `GET /luma/category-events` | `slug` (query "family" \| "books" \| "games" \| "tech" \| "food" \| "ai" \| "running" \| "arts" \| "climate" \| "fitness" \| "wellness" \| "crypto" required)<br>`query` (query string)<br>`pagination_limit` (query number)<br>`pagination_cursor` (query string)<br>`latitude` (query number)<br>`longitude` (query number) | `ApiKeyAuth` | `LumaCategoryEventsResponse` |  |
| luma | `luma.discover` | `luma-discover` | `GET /luma/discover` | `latitude` (query number required)<br>`longitude` (query number required) | `ApiKeyAuth` | `LumaDiscoverResponse` |  |
| luma | `luma.event` | `luma-event` | `GET /luma/event` | `event_api_id` (query string required) | `ApiKeyAuth` | `LumaEventResponse` |  |
| luma | `luma.place` | `luma-place` | `GET /luma/place` | `slug` (query string required) | `ApiKeyAuth` | `LumaPlaceResponse` |  |
| luma | `luma.placeCalendars` | `luma-place-calendars` | `GET /luma/place-calendars` | `slug` (query string required) | `ApiKeyAuth` | `LumaPlaceCalendarsResponse` |  |
| luma | `luma.placeEvents` | `luma-place-events` | `GET /luma/place-events` | `place_slug` (query string required)<br>`query` (query string)<br>`pagination_limit` (query number)<br>`pagination_cursor` (query string) | `ApiKeyAuth` | `LumaPlaceEventsResponse` |  |
| luma | `luma.places` | `luma-places` | `GET /luma/places` | `latitude` (query number)<br>`longitude` (query number) | `ApiKeyAuth` | `LumaPlacesResponse` |  |
| luma | `luma.user` | `luma-user` | `GET /luma/user` | `user` (query string required) | `ApiKeyAuth` | `LumaUserResponse` |  |
| luma | `luma.userEvents` | `luma-user-events` | `GET /luma/user-events` | `user` (query string required)<br>`period` (query "future" \| "past")<br>`pagination_limit` (query number)<br>`pagination_cursor` (query string) | `ApiKeyAuth` | `LumaUserEventsResponse` |  |
