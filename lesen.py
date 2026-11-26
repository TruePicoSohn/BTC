# Liest eine gepackte Tick-Tagesdatei aus diesem Repo und gibt sie als DataFrame zurueck (verlustfrei).
# Databento MNQ-Trades: t (ns UTC), price, size, side (B = Kaeufer aggressiv, A = Verkaeufer, N = keine), inst
# Binance: price, size, side (B = Kaeufer aggressiv, A = Verkaeufer aggressiv), t (ms UTC)
# HistData (z. B. histdata/XAUUSD_ticks): t (ms UTC), bid, ask
# Beispiel:  from lesen import lies;  df = lies("binance/XAUUSDT_perp_ticks/2026-11-10.parquet")
import sys, os, glob, json, numpy as np, pandas as pd, pyarrow as pa, pyarrow.parquet as pq

def entpacke(tab):
    meta = json.loads(tab.schema.metadata[b"pack"]); c = {k: tab.column(k).to_numpy().astype(np.int64) for k in tab.column_names}
    if meta["art"] == "databento_trades":   # CME-Trades (Databento): t ns UTC, price, size, side B/A/N (Aggressor), inst = Kontrakt-ID
        t = np.cumsum(c["dt"]) - c["dt"][0] + meta["t0"]; p = np.cumsum(c["dp"]) - c["dp"][0] + meta["p0"]
        inst = np.cumsum(c["dinst"]) - c["dinst"][0] + meta["inst0"]
        return pd.DataFrame({"t": t, "price": p * meta["tick"], "size": c["q"], "side": np.select([c["seite"] == 1, c["seite"] == -1], ["B", "A"], "N"), "inst": inst})
    t = np.cumsum(c["dt"]); t[:] += meta["t0"] - (t[0] if len(t) else 0)
    if meta["art"] == "binance":
        p = np.cumsum(c["dp"]); p += meta["p0"] - (p[0] if len(p) else 0)
        return pd.DataFrame({"price": p / 10 ** meta["dez_p"], "size": c["q"] / 10 ** meta["dez_q"], "side": np.where(c["kauf"] == 1, "B", "A"), "t": t})
    b = np.cumsum(c["db"]); b += meta["b0"] - (b[0] if len(b) else 0)
    if meta["art"] == "histdata":   # HistData-Ticks: t ms UTC, bid, ask
        return pd.DataFrame({"t": t, "bid": b / 10 ** meta["dez_p"], "ask": (b + c["spr"]) / 10 ** meta["dez_p"]})
    return pd.DataFrame({"t": t, "bid": b / 10 ** meta["dez_p"], "ask": (b + c["spr"]) / 10 ** meta["dez_p"],
                         "bv": c["bv"] / 10 ** meta["dez_v"], "av": c["av"] / 10 ** meta["dez_v"]})


def lies(pfad):
    return entpacke(pq.read_table(pfad))

if __name__ == "__main__":
    print(lies(sys.argv[1]).head())
