import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class LumaClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-luma-js/0.2.0" });
    this["calendar"] = (...args) => this.request("luma-calendar", ...args);
    this["calendarEvents"] = (...args) => this.request("luma-calendar-events", ...args);
    this["categories"] = (...args) => this.request("luma-categories", ...args);
    this["category"] = (...args) => this.request("luma-category", ...args);
    this["categoryEvents"] = (...args) => this.request("luma-category-events", ...args);
    this["discover"] = (...args) => this.request("luma-discover", ...args);
    this["event"] = (...args) => this.request("luma-event", ...args);
    this["place"] = (...args) => this.request("luma-place", ...args);
    this["placeCalendars"] = (...args) => this.request("luma-place-calendars", ...args);
    this["placeEvents"] = (...args) => this.request("luma-place-events", ...args);
    this["places"] = (...args) => this.request("luma-places", ...args);
    this["user"] = (...args) => this.request("luma-user", ...args);
    this["userEvents"] = (...args) => this.request("luma-user-events", ...args);
  }
}

export { LumaClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.2.0";
export default LumaClient;
