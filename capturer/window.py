"""¿Qué partidos toca capturar ahora? Ventana T-15..T-0 antes del kickoff."""
import datetime as dt

WINDOW_MIN = 15


def _parse(iso):
    return dt.datetime.fromisoformat(iso.replace("Z", "+00:00"))


def due_matches(schedule, now, captured_keys):
    """schedule: list {home,away,kickoff_utc}. now: datetime tz-aware.
    captured_keys: set de (home,away) ya en closing_lines.
    Devuelve los partidos con kickoff en (now, now+WINDOW_MIN] aún no capturados."""
    out = []
    horizon = now + dt.timedelta(minutes=WINDOW_MIN)
    for m in schedule:
        ko = _parse(m["kickoff_utc"])
        if now < ko <= horizon and (m["home"], m["away"]) not in captured_keys:
            out.append(m)
    return out
