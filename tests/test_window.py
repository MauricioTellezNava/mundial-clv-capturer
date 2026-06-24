import datetime as dt
from capturer import window


def _now(s):
    return dt.datetime.fromisoformat(s).replace(tzinfo=dt.timezone.utc)


def test_due_matches_within_window_and_not_yet_captured():
    schedule = [
        {"home": "A", "away": "B", "kickoff_utc": "2026-06-20T19:00:00Z"},
        {"home": "C", "away": "D", "kickoff_utc": "2026-06-20T22:00:00Z"},
        {"home": "E", "away": "F", "kickoff_utc": "2026-06-20T18:30:00Z"},
    ]
    captured = {("A", "B")}
    due = window.due_matches(schedule, _now("2026-06-20T18:52:00Z"), captured)
    assert due == []

    due2 = window.due_matches(schedule, _now("2026-06-20T18:52:00Z"), set())
    assert [m["home"] for m in due2] == ["A"]
