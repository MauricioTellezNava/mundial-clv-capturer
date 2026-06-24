"""Cliente de The Odds API (v4). Una request devuelve varios bookmakers (incl.
Pinnacle) -> cada uno de-vigeado a (h,d,a). El consenso (mediana entre libros)
lo hace capturer.consensus."""
import requests

from capturer.consensus import devig_decimal

BASE = "https://api.the-odds-api.com/v4/sports/soccer_fifa_world_cup/odds"


def event_to_book_probs(event):
    """Evento de la API -> lista de (h,d,a) de-vigeadas, una por bookmaker."""
    home, away = event["home_team"], event["away_team"]
    books = []
    for bk in event.get("bookmakers", []):
        h2h = next((m for m in bk.get("markets", []) if m["key"] == "h2h"), None)
        if not h2h:
            continue
        price = {o["name"]: o["price"] for o in h2h["outcomes"]}
        if home in price and away in price and "Draw" in price:
            books.append(devig_decimal([price[home], price["Draw"], price[away]]))
    return books


def fetch_events(api_key, regions="eu,us,uk"):
    """GET de los eventos con cuotas h2h decimales. Lanza en error HTTP."""
    r = requests.get(BASE, params={"apiKey": api_key, "regions": regions,
                                   "markets": "h2h", "oddsFormat": "decimal"},
                     timeout=30)
    r.raise_for_status()
    return r.json()
