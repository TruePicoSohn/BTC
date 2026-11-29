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
| `binance/ETHUSDT_1m_klines/` | ETHUSDT 1-Minuten-Kerzen (Original-Zips von Binance, SHA256 gegen die .CHECKSUM-Dateien geprueft; Binance-1m = Kerzen aus Ticks, an BTC geprueft) | 2017-11 – 2026-10 | data.binance.vision |
| `binance/BTCUSDT_1m_klines/` | BTCUSDT 1-Minuten-Kerzen (Original-Zips von Binance) | 2019-01 – 2026-10 | data.binance.vision |
| `tardis/XAUUSDT/` | Orderbuch Gold-Perpetual: 25 Stufen je Änderung (`book_snapshot_25`) + beste Quotes (`quotes`), Original-CSV von Tardis.dev | jeweils 1. des Monats 01–11/2026 | datasets.tardis.dev (kostenlose Tage) |
| `histdata/NAS100_1m/` | Nasdaq-100 (CFD-Kurs, Bid/Ask-Mitte) 1-Minuten-OHLC, Index = UTC, Spalten o h l c, sp = Median-Spread, n = Ticks; Ersatz für MNQ (Korrelation 1-Min-Renditen 0,92 mit echtem MNQ 09/2025–09/2026) | 2020-01 – 2026-10 | HistData-Ticks, gebaut mit `chat-trading/backtest/nacht/r560_nq_minuten.py` |

| `histdata/XAUUSD_ticks/JJJJ/` | **Gold XAUUSD Ticks (Bid/Ask je Tick)**, Tagesdateien, Spalten t (ms), bid, ask; t = HistData-Etikett + 5 h - **ACHTUNG: im Sommer 1 h zu spaet** (Etiketten bis 2018 NY-Ortszeit mit US-Sommerzeit, ab 2019 London - 5 h) -> echte UTC mit `lesen.histdata_echt_utc(t)` (geprueft 27.11.2026) | 2009-03 – 2026-11-13 | histdata.com (kostenlos) |
| `histdata/USDJPY_1m/` | **USD/JPY 1-Minuten-Kerzen** aus HistData-Ticks (Bid/Ask-Mitte), Spalten t (UTC-Sekunde, Zeit korrigiert mit `lesen.histdata_echt_utc`), o h l c, n Ticks, sp Median-Spread; je Jahr eine Datei; gebaut mit `chat-trading/backtest/nacht/r681a_histdata_minuten.py` (r762, Gotobi/Tokio-Fixing) | 2013-01 – 2026-11-13 | histdata.com (kostenlos) |
| `histdata/XAGUSD_1m/`, `histdata/EURUSD_1m/`, `histdata/WTIUSD_1m/`, `histdata/BCOUSD_1m/` | **Silber, EUR/USD, WTI- und Brent-Rohoel 1-Minuten-Kerzen** aus HistData-Ticks (Bid/Ask-Mitte), Spalten t (UTC-Sekunde, Zeit korrigiert mit `lesen.histdata_echt_utc`, Pause 17-18 NY geprueft), o h l c, n Ticks, sp Median-Spread; je Jahr eine Datei; gebaut mit `chat-trading/backtest/nacht/r681a_histdata_minuten.py` | XAG/EUR 2013-01 – 2026-11, WTI 2017-01 – 2023-11, Brent 2017-01 – 2026-11 | histdata.com (kostenlos) |
| `databento/MNQ_1m/` | **Echte CME-MNQ-Minutenkerzen** (ohlcv-1m), alle Einzelkontrakte (Spalte sym/inst), t = Unix-Sekunde UTC, je Jahr eine Datei | 2019-05 – 2026-11 | Databento GLBX.MDP3 (bezahlt) |
| `databento/NQ_1m/` | E-mini NQ Minutenkerzen, Hauptkontrakt (continuous v.0) | 2010-06 – 2026-11 | Databento GLBX.MDP3 (bezahlt) |
| `databento/MNQ_trades/JJJJ/` | **Echte MNQ-Ticks: jeder Trade** (Preis, Groesse, Aggressor-Seite, Kontrakt), ganze Globex-Sitzung, je Tag eine Datei, gepackt -> `lies()` | 2024-11-24 – 2026-11-23 | Databento GLBX.MDP3 trades (bezahlt) |

Je Tag eine Datei (UTC-Tag), alle unter 20 MB. Ausnahme `histdata/NAS100_1m/`: je Jahr eine Datei (~7 MB, zstd).
