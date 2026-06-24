# mundial-clv-capturer

Cloud "closing-line capturer" para el tracker de CLV del Mundial. Cada 5 min (cron de GitHub Actions) detecta los partidos en ventana T-15..T-0, toma cuotas multi-book de The Odds API, las de-vigea, calcula el consenso (mediana) y escribe la línea de cierre en la pestaña `closing_lines` del Google Sheet (idempotente).

Despliegue: GitHub Actions (`.github/workflows/capture.yml`) ejecuta `python -m capturer.main`.

Secrets/env vars requeridas: `SERVICE_ACCOUNT_JSON` (contenido del JSON de la service account), `SPREADSHEET_ID`, `ODDS_API_KEY`.
