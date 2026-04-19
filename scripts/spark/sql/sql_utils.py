import re
from pyspark.sql import functions as F

def norm(name):
    return re.sub(r"[^a-z0-9]+", "", str(name).lower())

def normalize_columns(df):
    for c in list(df.columns):
        nc = norm(c)
        if nc != c and nc not in df.columns:
            df = df.withColumnRenamed(c, nc)
    return df

def choose_col(columns, *candidates):
    wanted = [norm(c) for c in candidates]
    for c in columns:
        if norm(c) in wanted:
            return c
    for c in columns:
        nc = norm(c)
        if any(w in nc for w in wanted):
            return c
    return None

def derive_hour(df):
    if "hour" in df.columns:
        return df
    ts = choose_col(df.columns, "timestamp", "datetime", "time")
    if ts:
        df = df.withColumn("hour", F.hour(F.to_timestamp(F.col(ts))))
    return df
