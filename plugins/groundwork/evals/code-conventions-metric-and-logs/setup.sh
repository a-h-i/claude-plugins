#!/usr/bin/env bash
set -euo pipefail
mkdir -p src
cat > src/metrics.ts <<"TS"
import { Counter } from "prom-client";
export const ordersSynced = new Counter({ name: "orders_synced_total", help: "Orders synced", labelNames: ["result"] });
TS
cat > src/sync.ts <<"TS"
import { logger } from "./logger";
export async function syncOrders(orders: { id: string }[], push: (id: string) => Promise<boolean>) {
  for (const order of orders) {
    await push(order.id);
  }
}
TS
cat > src/logger.ts <<"TS"
export const logger = { debug: console.debug, info: console.info, error: console.error };
TS
