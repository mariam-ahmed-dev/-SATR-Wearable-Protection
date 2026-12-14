"""Synthetic (SIMULATED) IMU generators for tests only. Never presented as real measurements."""
import io
import numpy as np
import pandas as pd


def make_recording(rate=100, seconds=20, impact_at=(8.0,), seed=1, labels=True):
    rng = np.random.default_rng(seed)
    n = int(rate * seconds)
    t = np.arange(n) * 1000.0 / rate
    ax = rng.normal(0, 0.03, n); ay = rng.normal(0, 0.03, n); az = 1 + rng.normal(0, 0.03, n)
    gx = rng.normal(0, 2, n); gy = rng.normal(0, 2, n); gz = rng.normal(0, 2, n)
    lab = np.zeros(n, dtype=int)
    for s in impact_at:
        i = int(s * rate)
        az[i - 10:i] = 0.1          # dip
        az[i:i + 3] = 4.0           # impact
        gx[i - 10:i + 5] = 300
        lab[i - 20:i + 20] = 1
    df = pd.DataFrame({"timestamp_ms": t, "ax_g": ax, "ay_g": ay, "az_g": az,
                       "gx_dps": gx, "gy_dps": gy, "gz_dps": gz})
    if labels:
        df["label"] = lab
    return df


def to_csv(df):
    return df.to_csv(index=False).encode()
