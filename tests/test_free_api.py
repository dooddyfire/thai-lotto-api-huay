import unittest
from datetime import date
from unittest.mock import patch
from free_api.server import LotteryService, PendingResult, SourceError, candidates, draw_date, parse_results


def fixture(first="001234", draw="16112569"):
    html = f'<link rel="canonical" href="https://news.sanook.com/lotto/check/{draw}/">'
    for label, values in [("รางวัลที่ 1", [first]), ("เลขหน้า 3 ตัว", ["001", "002"]),
                          ("เลขท้าย 3 ตัว", ["003", "004"]), ("เลขท้าย 2 ตัว", ["06"])]:
        html += '<div class="lottocheck__column"><span class="default-font--reward">' + label + '</span>'
        html += ''.join(f'<strong class="lotto__number">{n}</strong>' for n in values) + '</div>'
    return html


class Tests(unittest.TestCase):
    def test_leading_zeroes_and_date(self):
        result = parse_results(fixture(), "16112569")
        self.assertEqual(result["prizes"]["first"], ["001234"])
        self.assertEqual(result["prizes"]["back_two"], ["06"])
        self.assertEqual(result["draw_date"], "2026-11-16")

    def test_pending_not_returned_as_numbers(self):
        with self.assertRaises(PendingResult):
            parse_results(fixture("------"), "16112569")

    def test_changed_markup_and_wrong_draw(self):
        for html in [fixture().replace('lottocheck__column', 'changed'), fixture(draw="01112569")]:
            with self.assertRaises(SourceError):
                parse_results(html, "16112569")

    def test_dates_sorted_and_future_ignored(self):
        html = ''.join(f'<a href="/lotto/check/{x}/">draw</a>' for x in
                       ["01112569", "01122569", "16112569", "32112569", "16112569"])
        self.assertEqual(candidates(html, date(2026, 11, 30)), ["16112569", "01112569"])
        with self.assertRaises(ValueError):
            draw_date("31022569")

    def test_cache_no_second_fetch(self):
        service = LotteryService()
        with patch.object(service, "fetch", return_value=fixture()) as fetch:
            self.assertFalse(service.get("16112569")["cached"])
            self.assertTrue(service.get("16112569")["cached"])
            self.assertEqual(fetch.call_count, 1)

    def test_latest_skips_pending(self):
        service = LotteryService()
        index = '<a href="/lotto/check/16112569/">new</a><a href="/lotto/check/01112569/">old</a>'
        with patch.object(service, "fetch", side_effect=[index, fixture("------"), fixture(draw="01112569")]):
            self.assertEqual(service.get()["draw_id"], "01112569")

    def test_failure_cooldown(self):
        service = LotteryService()
        with patch.object(service, "fetch", side_effect=SourceError("down")) as fetch:
            for _ in range(2):
                with self.assertRaises(SourceError):
                    service.get()
            self.assertEqual(fetch.call_count, 1)

    def test_network_error_does_not_fall_back_to_old_draw(self):
        service = LotteryService()
        index = '<a href="/lotto/check/16112569/">new</a><a href="/lotto/check/01112569/">old</a>'
        with patch.object(service, "fetch", side_effect=[index, SourceError("down")]) as fetch:
            with self.assertRaises(SourceError):
                service.get()
            self.assertEqual(fetch.call_count, 2)


if __name__ == "__main__":
    unittest.main()
