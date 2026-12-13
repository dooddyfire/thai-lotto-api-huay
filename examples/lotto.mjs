// Run on the server with Node.js 22+; never embed your key in browser code.
import { parseArgs } from "node:util";

const routes = {
  all: "/lotto/huay", government: "/lotto", hanoi: "/lotto/huay",
  laos: "/lotto/huay", yeekee: "/lotto/yeekee", stock: "/lotto/stock",
  thaiyen: "/lotto/thaiyen", types: "/lotto/history/types",
  "huay-types": "/lotto/huay/types", provider: "/lotto/huay",
  history: "/lotto/history", schedule: "/lotto/schedule", lucky: "/lotto/lucky-numbers",
};
const category = process.argv[2] ?? "all";
const key = process.env.LOTTO_API_KEY;
if (!Object.hasOwn(routes, category) || !key) {
  console.error("Set LOTTO_API_KEY and choose: " + Object.keys(routes).join(", "));
  process.exitCode = 1;
} else {
  const url = new URL("https://api.supapongai.com/api/v1" + routes[category]);
  if (["hanoi", "laos"].includes(category)) url.searchParams.set("type", category);
  const paging = ["date", "limit", "offset", "date-from", "date-to"];
  const flags = {
    history: [...paging, "slug", "kind"], thaiyen: paging, government: ["date"],
    schedule: ["year"], provider: ["slug"], "huay-types": ["type"],
  };
  const options = Object.fromEntries((flags[category] ?? []).map(k => [k, {type: "string"}]));
  try {
    const { values } = parseArgs({ args: process.argv.slice(3), options });
    if (category === "provider") {
      if (!/^[a-zA-Z0-9_-]+$/.test(values.slug ?? "")) throw new Error("Use --slug with a provider code");
      url.pathname += "/" + values.slug;
      delete values.slug;
    }
    if (category === "schedule" && !values.year) throw new Error("Use --year 2569 or --year 2026");
    if (values.date && (values["date-from"] || values["date-to"])) throw new Error("Choose a single date or a date range");
    for (const [name, value] of Object.entries(values)) url.searchParams.set(name.replace("-", "_"), value);
    const response = await fetch(url, {
      redirect: "error", headers: { "X-API-KEY": key }, signal: AbortSignal.timeout(30_000),
    });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const payload = await response.json();
    if (payload?.success === false) throw new Error("API returned success=false");
    console.log(JSON.stringify(payload, null, 2));
  } catch (error) {
    console.error("Request failed:", error.message);
    process.exitCode = 1;
  }
}
