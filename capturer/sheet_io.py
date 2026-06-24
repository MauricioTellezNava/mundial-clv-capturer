"""Lectura/escritura del Google Sheet para el capturador (gspread)."""
import gspread

CLOSING_TAB = "closing_lines"
SCHEDULE_TAB = "Calendario"
CLOSING_HEADER = ["date", "home", "away", "consensus_home", "consensus_draw",
                  "consensus_away", "n_sources", "captured_utc"]


def open_sheet(service_account_file, spreadsheet_id):
    gc = gspread.service_account(filename=service_account_file)
    return gc.open_by_key(spreadsheet_id)


def schedule_from_ws(ws):
    return [{"home": r["home"], "away": r["away"], "kickoff_utc": str(r["kickoff_utc"])}
            for r in ws.get_all_records() if r.get("kickoff_utc")]


def captured_keys_from_ws(ws):
    return {(r["home"], r["away"]) for r in ws.get_all_records()}


def closing_row(date, home, away, probs, n_sources, captured_utc):
    return [date, home, away, round(probs[0], 4), round(probs[1], 4),
            round(probs[2], 4), n_sources, captured_utc]


def ensure_closing_tab(sh):
    try:
        ws = sh.worksheet(CLOSING_TAB)
    except gspread.WorksheetNotFound:
        ws = sh.add_worksheet(title=CLOSING_TAB, rows=200, cols=len(CLOSING_HEADER))
        ws.update(values=[CLOSING_HEADER], range_name="A1", value_input_option="RAW")
    return ws


def append_closing(ws, row):
    ws.append_row(row, value_input_option="RAW")
