"""Read lottery JSON using a server-side LOTTO_API_KEY environment variable."""
import argparse
import json
import os
import sys
import re
import requests

BASE = "https://api.supapongai.com/api/v1"
ROUTES = {"all": "/lotto/huay", "government": "/lotto", "hanoi": "/lotto/huay",
          "laos": "/lotto/huay", "yeekee": "/lotto/yeekee", "stock": "/lotto/stock",
          "thaiyen": "/lotto/thaiyen", "types": "/lotto/history/types",
          "huay-types": "/lotto/huay/types", "provider": "/lotto/huay",
          "history": "/lotto/history", "schedule": "/lotto/schedule",
          "lucky": "/lotto/lucky-numbers"}


def main():
    parser = argparse.ArgumentParser(description="Fetch lottery results as JSON")
    parser.add_argument("--category", choices=ROUTES, default="all")
    parser.add_argument("--limit", type=int)
    parser.add_argument("--date")
    parser.add_argument("--slug")
    parser.add_argument("--kind", choices=["thai", "stock", "huay", "thaiyen", "yeekee"])
    parser.add_argument("--offset", type=int)
    parser.add_argument("--date-from")
    parser.add_argument("--date-to")
    parser.add_argument("--year", type=int)
    parser.add_argument("--type", choices=["hanoi", "laos"])
    args = parser.parse_args()
    path = ROUTES[args.category]
    paging = {"date", "limit", "offset", "date_from", "date_to"}
    allowed = {"government": {"date"}, "provider": {"slug"}, "huay-types": {"type"},
               "thaiyen": paging, "history": paging | {"slug", "kind"}, "schedule": {"year"}}
    params = {k: v for k, v in vars(args).items() if k != "category" and v is not None}
    if params.keys() - allowed.get(args.category, set()):
        parser.error("Unsupported option for this category")
    if args.category == "schedule" and args.year is None:
        parser.error("Use --year 2569 or --year 2026")
    if args.category == "provider":
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", args.slug or ""):
            parser.error("Use --slug with a provider code")
        path += "/" + params.pop("slug")
    if args.date and (args.date_from or args.date_to):
        parser.error("Choose a single date or a date range")
    if args.offset is not None and args.offset < 0:
        parser.error("--offset must be nonnegative")
    if args.limit is not None and not 1 <= args.limit <= 500:
        parser.error("--limit must be between 1 and 500")
    key = os.environ.get("LOTTO_API_KEY")
    if not key:
        parser.error("Set LOTTO_API_KEY to your lotto-category API key")
    if args.category in ("hanoi", "laos"):
        params["type"] = args.category
    try:
        response = requests.get(BASE + path,
                                headers={"X-API-KEY": key}, params=params, timeout=30,
                                allow_redirects=False)
        if response.is_redirect:
            print("Unexpected redirect", file=sys.stderr)
            return 1
        response.raise_for_status()
        payload = response.json()
        if isinstance(payload, dict) and payload.get("success") is False:
            print("API returned success=false; inspect your portal documentation.", file=sys.stderr)
            return 1
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0
    except requests.exceptions.RequestException as error:
        status = getattr(getattr(error, "response", None), "status_code", None)
        print(f"Request failed ({'HTTP ' + str(status) if status else type(error).__name__}).", file=sys.stderr)
        return 1
    except ValueError:
        print("API returned invalid JSON.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
