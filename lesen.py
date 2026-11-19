# Liest eine gepackte Tick-Tagesdatei aus diesem Repo und gibt sie als DataFrame zurueck (verlustfrei).
# Binance: price, size, side (B = Kaeufer aggressiv, A = Verkaeufer aggressiv), t (ms UTC)
# Beispiel:  from lesen import lies;  df = lies("binance/XAUUSDT_perp_ticks/2026-11-10.parquet")
import sys, os, glob, json, numpy as np, pandas as pd, pyarrow as pa, pyarrow.parquet as pq

def entpacke(tab):
    meta = json.loads(tab.schema.metadata[b"pack"]); c = {k: tab.column(k).to_numpy().astype(np.int64) for k in tab.column_names}
    t = np.cumsum(c["dt"]); t[:] += meta["t0"] - (t[0] if len(t) else 0)
    if meta["art"] == "binance":
        p = np.cumsum(c["dp"]); p += meta["p0"] - (p[0] if len(p) else 0)
        return pd.DataFrame({"price": p / 10 ** meta["dez_p"], "size": c["q"] / 10 ** meta["dez_q"], "side": np.where(c["kauf"] == 1, "B", "A"), "t": t})
    b = np.cumsum(c["db"]); b += meta["b0"] - (b[0] if len(b) else 0)
    return pd.DataFrame({"t": t, "bid": b / 10 ** meta["dez_p"], "ask": (b + c["spr"]) / 10 ** meta["dez_p"],
                         "bv": c["bv"] / 10 ** meta["dez_v"], "av": c["av"] / 10 ** meta["dez_v"]})


def lies(pfad):
    return entpacke(pq.read_table(pfad))

if __name__ == "__main__":
    print(lies(sys.argv[1]).head())
