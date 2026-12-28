import { IKEAClient } from "../src/index.js";

const client = new IKEAClient({ apiKey: "test-key" });
void client.availability({"item_no": "sample"});
void client.request("ikea-availability", {"item_no": "sample"});
const streamResponse: Promise<Response> = client.request("ikea-availability", {"item_no": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("ikea-availability", {"item_no": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.availability({"item_no": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("ikea-availability", {"item_no": "sample", "country": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("ikea-availability", {"item_no": "sample"}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("ikea-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.availability();
