import datetime as dt
from capturer import main


def test_run_capture_writes_due_matches(monkeypatch):
    schedule = [{"home": "A", "away": "B", "kickoff_utc": "2026-06-20T19:00:00Z"}]
    written = []

    fake_event = {"home_team": "A", "away_team": "B", "bookmakers": [
        {"key": "pinnacle", "markets": [{"key": "h2h", "outcomes": [
            {"name": "A", "price": 1.8}, {"name": "B", "price": 4.5},
            {"name": "Draw", "price": 3.6}]}]}]}

    deps = main.Deps(
        now=dt.datetime.fromisoformat("2026-06-20T18:52:00+00:00"),
        schedule=lambda: schedule,
        captured=lambda: set(),
        fetch_events=lambda: [fake_event],
        write=lambda row: written.append(row),
    )
    n = main.run_capture(deps)
    assert n == 1
    assert written[0][1:3] == ["A", "B"]
    assert abs(sum(written[0][3:6]) - 1.0) < 1e-6
