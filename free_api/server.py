"""Self-hosted read-only JSON API. Run: python -m free_api.server."""
import argparse
from collections import OrderedDict
from datetime import date, datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import re
from threading import Lock
import time
from urllib.parse import urlparse
from zoneinfo import ZoneInfo

from bs4 import BeautifulSoup
import requests

ORIGIN = "https://news.sanook.com"
INDEX = ORIGIN + "/lotto/"
TZ = ZoneInfo("Asia/Bangkok")
# Only these four prize groups are provided by this starter API.
GROUPS = {
    "รางวัลที่ 1": ("first", 1, 6),
    "เลขหน้า 3 ตัว": ("front_three", 2, 3),
    "เลขท้าย 3 ตัว": ("back_three", 2, 3),
    "เลขท้าย 2 ตัว": ("back_two", 1, 2),
}


class SourceError(Exception):
    pass


class PendingResult(SourceError):
    pass


def draw_date(draw_id):
    if not re.fullmatch(r"[0-9]{8}", draw_id):
        raise ValueError("Use DDMMBBBB with a Buddhist Era year, e.g. 16112569")
    year = int(draw_id[4:]) - 543
    if year < 1900:
        raise ValueError("Invalid Buddhist Era year")
    return date(year, int(draw_id[2:4]), int(draw_id[:2]))


def candidates(html, today):
    soup = BeautifulSoup(html, "html.parser")
    found = {}
    for link in soup.select("a[href]"):
        target = urlparse(link["href"])
        if target.netloc and target.netloc != "news.sanook.com":
            continue
        match = re.fullmatch(r"/lotto/check/([0-9]{8})/?", target.path)
        if not match:
            continue
        draw_id = match[1]
        try:
            day = draw_date(draw_id)
        except ValueError:
            continue
        if day <= today:
            found[draw_id] = day
    return sorted(found, key=found.get, reverse=True)


def parse_results(html, draw_id):
    day = draw_date(draw_id)
    soup = BeautifulSoup(html, "html.parser")
    canonical = soup.select_one('link[rel="canonical"]')
    if not canonical or canonical.get("href", "").rstrip("/") != f"{ORIGIN}/lotto/check/{draw_id}":
        raise SourceError("Source draw identity could not be verified")
    prizes = {}
    for column in soup.select(".lottocheck__column"):
        label = column.select_one(".default-font--reward")
        if label is None or label.get_text(strip=True) not in GROUPS:
            continue
        key, count, digits = GROUPS[label.get_text(strip=True)]
        values = [node.get_text(strip=True) for node in column.select(".lotto__number")]
        if len(values) != count or any(not re.fullmatch(rf"[0-9]{{{digits}}}", v) for v in values):
            raise PendingResult("Core prize results are incomplete or unrecognized")
        if key in prizes:
            raise SourceError("Duplicate prize group; source markup may have changed")
        prizes[key] = values
    if len(prizes) != len(GROUPS):
        if "รอผลสลากกินแบ่งรัฐบาล" in soup.get_text():
            raise PendingResult("Waiting for draw results")
        raise SourceError("Expected prize groups missing; source markup may have changed")
    return {"draw_id": draw_id, "draw_date": day.isoformat(),
            "scope": "four_core_prize_groups", "prizes": prizes,
            "source": {"name": "Sanook", "url": f"{ORIGIN}/lotto/check/{draw_id}/"}}


class LotteryService:
    def __init__(self):
        self.cache = OrderedDict()
        self.lock = Lock()
        self.retry_after = 0.0

    def fetch(self, url):
        try:
            response = requests.get(url, timeout=(5, 20), allow_redirects=False,
                                    headers={"User-Agent": "ThaiLotteryAPI/1.0 (self-hosted result reader)"})
            if response.status_code != 200:
                raise SourceError(f"Source returned HTTP {response.status_code}")
            return response.content.decode("utf-8")
        except (requests.RequestException, UnicodeError) as error:
            raise SourceError("Could not read source HTML") from error

    def get(self, draw_id=None):
        key = draw_id or "latest"
        if draw_id and draw_date(draw_id) > datetime.now(TZ).date():
            raise ValueError("Future draws are not available")
        with self.lock:
            now = time.monotonic()
            if key in self.cache and self.cache[key][0] > now:
                return {**self.cache[key][1], "cached": True}
            if now < self.retry_after:
                raise SourceError("Source temporarily unavailable; retry after 60 seconds")
            try:
                if draw_id:
                    result = parse_results(self.fetch(f"{ORIGIN}/lotto/check/{draw_id}/"), draw_id)
                else:
                    ids = candidates(self.fetch(INDEX), datetime.now(TZ).date())
                    if not ids:
                        raise SourceError("No draw links found")
                    result = None
                    # Fail on a broken page/network; skip only incomplete result pages.
                    for candidate in ids[:3]:
                        try:
                            result = parse_results(self.fetch(f"{ORIGIN}/lotto/check/{candidate}/"), candidate)
                            break
                        except PendingResult:
                            continue
                    if result is None:
                        raise PendingResult("No complete core results in the three newest linked draws")
                payload = {"success": True, **result,
                           "fetched_at": datetime.now(TZ).isoformat(),
                           "selection": "latest_complete_linked_draw" if not draw_id else "requested_draw"}
                self.cache[key] = (time.monotonic() + 300, payload)
                self.cache.move_to_end(key)
                while len(self.cache) > 128:
                    self.cache.popitem(last=False)
                return {**payload, "cached": False}
            except SourceError:
                self.retry_after = time.monotonic() + 60
                raise


SERVICE = LotteryService()


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlparse(self.path).path
        try:
            if path == "/health":
                return self.send_json(200, {"status": "ok", "checks_upstream": False})
            if path in ("/latest", "/api/v1/government/latest"):
                return self.send_json(200, SERVICE.get())
            match = re.fullmatch(r"/lotto/([0-9]{8})", path)
            if match:
                return self.send_json(200, SERVICE.get(match[1]))
            self.send_json(404, {"success": False, "error": "Route not found"})
        except ValueError as error:
            self.send_json(400, {"success": False, "error": str(error)})
        except PendingResult as error:
            self.send_json(503, {"success": False, "error": str(error)})
        except SourceError as error:
            self.send_json(502, {"success": False, "error": str(error)})

    def send_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()
    server = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"Lottery API: http://{args.host}:{args.port}/latest", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
