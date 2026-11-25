# Marktdaten (Tickdaten), dauerhaft gesichert

Gepackt mit `chat-trading/backtest/nacht/daten_sichern.py` (Ganzzahlen + Differenzen + zstd), verlustfrei und beim Packen gegen das Original geprüft.
Lesen: `python3 lesen.py binance/XAUUSDT_perp_ticks/2026-11-10.parquet` bzw. `from lesen import lies`.

| Ordner | Inhalt | Zeitraum | Quelle |
|---|---|---|---|
| `binance/BTCUSDT_spot_ticks/` | BTCUSDT Spot, jeder Trade (aggTrades) mit Aggressor-Seite | 2026-03-01 – 2026-11-17 | data.binance.vision |
| `binance/XAUUSDT_perp_ticks/` | Gold-Perpetual XAUUSDT | 2025-12-11 – 2026-11-18 | data.binance.vision |
| `binance/XAGUSDT_perp_ticks/` | Silber-Perpetual XAGUSDT | 2026-01-07 – 2026-11-18 | data.binance.vision |
| `binance/XPTUSDT_perp_ticks/` | Platin-Perpetual XPTUSDT | 2026-01 – 2026-11-18 | data.binance.vision |
| `binance/EURUSDT_spot_ticks/` | EUR/USDT Spot (Ersatz für EURUSD) | 2025-12-01 – 2026-11-18 | data.binance.vision |
| `binance/BTCUSDT_1m_klines/` | BTCUSDT 1-Minuten-Kerzen (Original-Zips von Binance) | 2019-01 – 2026-10 | data.binance.vision |
| `tardis/XAUUSDT/` | Orderbuch Gold-Perpetual: 25 Stufen je Änderung (`book_snapshot_25`) + beste Quotes (`quotes`), Original-CSV von Tardis.dev | jeweils 1. des Monats 01–11/2026 | datasets.tardis.dev (kostenlose Tage) |
| `histdata/NAS100_1m/` | Nasdaq-100 (CFD-Kurs, Bid/Ask-Mitte) 1-Minuten-OHLC, Index = UTC, Spalten o h l c, sp = Median-Spread, n = Ticks; Ersatz für MNQ (Korrelation 1-Min-Renditen 0,92 mit echtem MNQ 09/2025–09/2026) | 2020-01 – 2026-10 | HistData-Ticks, gebaut mit `chat-trading/backtest/nacht/r560_nq_minuten.py` |

Je Tag eine Datei (UTC-Tag), alle unter 20 MB. Ausnahme `histdata/NAS100_1m/`: je Jahr eine Datei (~7 MB, zstd).
