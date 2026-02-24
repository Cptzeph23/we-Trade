import pandas as pd
df = pd.read_feather(r'tests/testdata/ETH_BTC-5m.feather')
print(f"Start: {df.date.min()}")
print(f"End: {df.date.max()}")
