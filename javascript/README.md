# @crawlora-org/luma — Luma API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Luma API.
It exposes 13 API endpoints for public event, calendar, category, and place discovery through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-javascript-homepage). It does not run a browser or scrape Luma locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Luma or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-javascript-pricing)

## Install

```sh
npm install @crawlora-org/luma
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=luma-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { LumaClient } from "@crawlora-org/luma";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new LumaClient({ apiKey });
const result1 = await client.categories({});
console.log(result1);
const result2 = await client.places({ latitude: 40.7128, longitude: -74.006 });
console.log(result2);
```

The client also exports `Client` as an alias for `LumaClient`. Operation
methods are available directly in camelCase and through the `luma`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-luma/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-luma/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Luma API endpoints

This package exposes each route below as a direct method and through the `luma` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-luma/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
