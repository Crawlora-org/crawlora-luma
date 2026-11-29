# Crawlora Luma Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `13`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| luma | `luma.calendar` | `luma-calendar` | `GET /luma/calendar` | `slug` (query String required) | `ApiKeyAuth` | `LumaCalendarResponse` |  |
| luma | `luma.calendar_events` | `luma-calendar-events` | `GET /luma/calendar-events` | `calendar_api_id` (query String required)<br>`period` (query String enum{future, past, specific})<br>`after` (query String)<br>`before` (query String)<br>`pagination_limit` (query i64)<br>`pagination_cursor` (query String) | `ApiKeyAuth` | `LumaCalendarEventsResponse` |  |
| luma | `luma.categories` | `luma-categories` | `GET /luma/categories` | none | `ApiKeyAuth` | `LumaCategoriesResponse` |  |
| luma | `luma.category` | `luma-category` | `GET /luma/category` | `slug` (query String enum{family, books, games, tech, food, ai, running, arts, climate, fitness, wellness, crypto} required) | `ApiKeyAuth` | `LumaCategoryResponse` |  |
| luma | `luma.category_events` | `luma-category-events` | `GET /luma/category-events` | `slug` (query String enum{family, books, games, tech, food, ai, running, arts, climate, fitness, wellness, crypto} required)<br>`query` (query String)<br>`pagination_limit` (query i64)<br>`pagination_cursor` (query String)<br>`latitude` (query f64)<br>`longitude` (query f64) | `ApiKeyAuth` | `LumaCategoryEventsResponse` |  |
| luma | `luma.discover` | `luma-discover` | `GET /luma/discover` | `latitude` (query f64 required)<br>`longitude` (query f64 required) | `ApiKeyAuth` | `LumaDiscoverResponse` |  |
| luma | `luma.event` | `luma-event` | `GET /luma/event` | `event_api_id` (query String required) | `ApiKeyAuth` | `LumaEventResponse` |  |
| luma | `luma.place` | `luma-place` | `GET /luma/place` | `slug` (query String required) | `ApiKeyAuth` | `LumaPlaceResponse` |  |
| luma | `luma.place_calendars` | `luma-place-calendars` | `GET /luma/place-calendars` | `slug` (query String required) | `ApiKeyAuth` | `LumaPlaceCalendarsResponse` |  |
| luma | `luma.place_events` | `luma-place-events` | `GET /luma/place-events` | `place_slug` (query String required)<br>`query` (query String)<br>`pagination_limit` (query i64)<br>`pagination_cursor` (query String) | `ApiKeyAuth` | `LumaPlaceEventsResponse` |  |
| luma | `luma.places` | `luma-places` | `GET /luma/places` | `latitude` (query f64)<br>`longitude` (query f64) | `ApiKeyAuth` | `LumaPlacesResponse` |  |
| luma | `luma.user` | `luma-user` | `GET /luma/user` | `user` (query String required) | `ApiKeyAuth` | `LumaUserResponse` |  |
| luma | `luma.user_events` | `luma-user-events` | `GET /luma/user-events` | `user` (query String required)<br>`period` (query String enum{future, past})<br>`pagination_limit` (query i64)<br>`pagination_cursor` (query String) | `ApiKeyAuth` | `LumaUserEventsResponse` |  |
