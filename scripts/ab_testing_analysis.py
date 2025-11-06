import os, pandas as pd, sqlalchemy
from scipy import stats

POSTGRES_URL = os.getenv("POSTGRES_URL")

df = pd.read_csv("data/ab_test_results.csv")

summary = df.groupby("group")["conversions"].agg(["count", "sum"])
summary["conversion_rate"] = summary["sum"] / summary["count"]

# Perform z-test
conv_a = df.loc[df["group"] == "A", "conversions"]
conv_b = df.loc[df["group"] == "B", "conversions"]
n1, n2 = len(conv_a), len(conv_b)
x1, x2 = conv_a.sum(), conv_b.sum()

# Manual z-test computation
p1, p2 = x1/n1, x2/n2
p_pool = (x1 + x2) / (n1 + n2)
z = (p1 - p2) / ((p_pool*(1-p_pool)*(1/n1 + 1/n2))**0.5)
from scipy.stats import norm
p_value = 2 * (1 - norm.cdf(abs(z)))

result = "Significant difference" if p_value < 0.05 else "No significant difference"
summary["p_value"] = p_value
summary["inference"] = result

engine = sqlalchemy.create_engine(POSTGRES_URL)
summary.to_sql("ab_test_summary", con=engine, if_exists="replace")
print(f"✅ Test complete: {result} (p = {p_value:.4f})")
