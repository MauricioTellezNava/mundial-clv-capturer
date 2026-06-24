from capturer import odds_theoddsapi as oa


def test_parse_event_books_to_consensus_inputs():
    event = {
        "home_team": "Spain", "away_team": "Uruguay",
        "bookmakers": [
            {"key": "pinnacle", "markets": [{"key": "h2h", "outcomes": [
                {"name": "Spain", "price": 1.5}, {"name": "Uruguay", "price": 7.0},
                {"name": "Draw", "price": 4.2}]}]},
            {"key": "bet365", "markets": [{"key": "h2h", "outcomes": [
                {"name": "Spain", "price": 1.55}, {"name": "Uruguay", "price": 6.5},
                {"name": "Draw", "price": 4.0}]}]},
        ],
    }
    books = oa.event_to_book_probs(event)
    assert len(books) == 2
    for h, d, a in books:
        assert abs((h + d + a) - 1.0) < 1e-6
        assert h > d and h > a
