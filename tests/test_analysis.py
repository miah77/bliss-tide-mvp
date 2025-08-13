import pandas as pd
from analysis import compute_fields, analyze_trends

def test_compute_fields():
    df = pd.DataFrame([{'date':'2025-01-01','pair':'EUR/USD','trader_group':'Non-Commercial','long':10,'short':7}])
    out = compute_fields(df)
    assert 'net' in out.columns
    assert out.loc[0,'net'] == 3

def test_analyze_trends():
    df = pd.DataFrame([
        {'date':'2025-01-01','pair':'EUR/USD','trader_group':'Non-Commercial','long':10,'short':7},
        {'date':'2025-01-08','pair':'EUR/USD','trader_group':'Non-Commercial','long':12,'short':7},
    ])
    out = analyze_trends(df)
    assert not out.empty
    assert set(['pair','trader_group','bias']).issubset(out.columns)
