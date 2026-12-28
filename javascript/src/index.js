import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class IKEAClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-ikea-js/0.1.0" });
    this["availability"] = (...args) => this.request("ikea-availability", ...args);
    this["categories"] = (...args) => this.request("ikea-categories", ...args);
    this["category"] = (...args) => this.request("ikea-category", ...args);
    this["product"] = (...args) => this.request("ikea-product", ...args);
    this["reviews"] = (...args) => this.request("ikea-reviews", ...args);
    this["search"] = (...args) => this.request("ikea-search", ...args);
    this["store"] = (...args) => this.request("ikea-store", ...args);
    this["stores"] = (...args) => this.request("ikea-stores", ...args);
    this["suggest"] = (...args) => this.request("ikea-suggest", ...args);
  }
}

export { IKEAClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default IKEAClient;
