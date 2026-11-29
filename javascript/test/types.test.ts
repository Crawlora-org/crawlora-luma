import { LumaClient } from "../src/index.js";

const client = new LumaClient({ apiKey: "test-key" });
void client.calendar({"slug": "sample"});
void client.request("luma-calendar", {"slug": "sample"});
const streamResponse: Promise<Response> = client.request("luma-calendar", {"slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("luma-calendar", {"slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.calendar({"slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("luma-calendar", {"slug": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("luma-calendar", {"slug": "sample"}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("luma-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.calendar();
