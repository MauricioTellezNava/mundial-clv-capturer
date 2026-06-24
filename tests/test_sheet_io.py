from capturer import sheet_io


class FakeWS:
    def __init__(self, records): self._records = records
    def get_all_records(self): return list(self._records)


def test_schedule_from_records():
    ws = FakeWS([{"date": "2026-06-20", "home": "A", "away": "B",
                  "kickoff_utc": "2026-06-20T19:00:00Z"}])
    sched = sheet_io.schedule_from_ws(ws)
    assert sched[0]["home"] == "A" and sched[0]["kickoff_utc"].endswith("Z")


def test_captured_keys_from_records():
    ws = FakeWS([{"home": "A", "away": "B", "consensus_home": 0.5,
                  "consensus_draw": 0.3, "consensus_away": 0.2}])
    assert sheet_io.captured_keys_from_ws(ws) == {("A", "B")}


def test_row_for_writes_consensus_and_timestamp():
    row = sheet_io.closing_row("2026-06-20", "A", "B", (0.52, 0.29, 0.19),
                               n_sources=3, captured_utc="2026-06-20T18:55:00Z")
    assert row == ["2026-06-20", "A", "B", 0.52, 0.29, 0.19, 3, "2026-06-20T18:55:00Z"]
