"""Orquesta una corrida de captura. Inyecta dependencias (Deps) para testear sin red."""
import datetime as dt
import os
from dataclasses import dataclass
from typing import Callable

from capturer import consensus, odds_theoddsapi as oa, sheet_io, window


@dataclass
class Deps:
    now: dt.datetime
    schedule: Callable
    captured: Callable
    fetch_events: Callable
    write: Callable


def run_capture(deps):
    """Captura la línea de cierre de los partidos en ventana. Devuelve cuántos escribió."""
    due = window.due_matches(deps.schedule(), deps.now, deps.captured())
    if not due:
        print("sin partidos en ventana -- nada que capturar")
        return 0
    events = deps.fetch_events()
    by_match = {(e["home_team"], e["away_team"]): e for e in events}
    n = 0
    stamp = deps.now.strftime("%Y-%m-%dT%H:%M:%SZ")
    for m in due:
        ev = by_match.get((m["home"], m["away"]))
        if not ev:
            print(f"sin cuotas para {m['home']} vs {m['away']} -- omitido")
            continue
        books = oa.event_to_book_probs(ev)
        if not books:
            print(f"sin libros h2h para {m['home']} vs {m['away']} -- omitido")
            continue
        probs = consensus.consensus(books)
        date = m["kickoff_utc"][:10]
        deps.write(sheet_io.closing_row(date, m["home"], m["away"], probs,
                                        n_sources=len(books), captured_utc=stamp))
        n += 1
    print(f"escritas {n} línea(s) de cierre")
    return n


def main():
    sa = os.environ["SERVICE_ACCOUNT_FILE"]
    sid = os.environ["SPREADSHEET_ID"]
    api_key = os.environ["ODDS_API_KEY"]
    sh = sheet_io.open_sheet(sa, sid)
    sched_ws = sh.worksheet(sheet_io.SCHEDULE_TAB)
    closing_ws = sheet_io.ensure_closing_tab(sh)
    deps = Deps(
        now=dt.datetime.now(dt.timezone.utc),
        schedule=lambda: sheet_io.schedule_from_ws(sched_ws),
        captured=lambda: sheet_io.captured_keys_from_ws(closing_ws),
        fetch_events=lambda: oa.fetch_events(api_key),
        write=lambda row: sheet_io.append_closing(closing_ws, row),
    )
    run_capture(deps)


if __name__ == "__main__":
    main()
