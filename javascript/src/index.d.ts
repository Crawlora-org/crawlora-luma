import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class LumaClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  calendar(params: OperationParamsMap["luma-calendar"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  calendarEvents(params: OperationParamsMap["luma-calendar-events"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["luma-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  category(params: OperationParamsMap["luma-category"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categoryEvents(params: OperationParamsMap["luma-category-events"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  discover(params: OperationParamsMap["luma-discover"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  event(params: OperationParamsMap["luma-event"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  place(params: OperationParamsMap["luma-place"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  placeCalendars(params: OperationParamsMap["luma-place-calendars"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  placeEvents(params: OperationParamsMap["luma-place-events"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  places(params?: OperationParamsMap["luma-places"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  user(params: OperationParamsMap["luma-user"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  userEvents(params: OperationParamsMap["luma-user-events"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  calendar(params: OperationParamsMap["luma-calendar"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  calendarEvents(params: OperationParamsMap["luma-calendar-events"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["luma-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  category(params: OperationParamsMap["luma-category"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categoryEvents(params: OperationParamsMap["luma-category-events"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  discover(params: OperationParamsMap["luma-discover"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  event(params: OperationParamsMap["luma-event"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  place(params: OperationParamsMap["luma-place"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  placeCalendars(params: OperationParamsMap["luma-place-calendars"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  placeEvents(params: OperationParamsMap["luma-place-events"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  places(params?: OperationParamsMap["luma-places"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  user(params: OperationParamsMap["luma-user"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  userEvents(params: OperationParamsMap["luma-user-events"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  calendar(...args: OperationRequestArgs<"luma-calendar">): Promise<OperationResponseMap["luma-calendar"]>;
  calendarEvents(...args: OperationRequestArgs<"luma-calendar-events">): Promise<OperationResponseMap["luma-calendar-events"]>;
  categories(...args: OperationRequestArgs<"luma-categories">): Promise<OperationResponseMap["luma-categories"]>;
  category(...args: OperationRequestArgs<"luma-category">): Promise<OperationResponseMap["luma-category"]>;
  categoryEvents(...args: OperationRequestArgs<"luma-category-events">): Promise<OperationResponseMap["luma-category-events"]>;
  discover(...args: OperationRequestArgs<"luma-discover">): Promise<OperationResponseMap["luma-discover"]>;
  event(...args: OperationRequestArgs<"luma-event">): Promise<OperationResponseMap["luma-event"]>;
  place(...args: OperationRequestArgs<"luma-place">): Promise<OperationResponseMap["luma-place"]>;
  placeCalendars(...args: OperationRequestArgs<"luma-place-calendars">): Promise<OperationResponseMap["luma-place-calendars"]>;
  placeEvents(...args: OperationRequestArgs<"luma-place-events">): Promise<OperationResponseMap["luma-place-events"]>;
  places(...args: OperationRequestArgs<"luma-places">): Promise<OperationResponseMap["luma-places"]>;
  user(...args: OperationRequestArgs<"luma-user">): Promise<OperationResponseMap["luma-user"]>;
  userEvents(...args: OperationRequestArgs<"luma-user-events">): Promise<OperationResponseMap["luma-user-events"]>;
}
export { LumaClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default LumaClient;
