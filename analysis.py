import pandas as pd

def compute_fields(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    if 'long' in df.columns and 'short' in df.columns:
        df['net'] = df['long'] - df['short']
    if 'date' in df.columns:
        df['date'] = pd.to_datetime(df['date'], errors='coerce')
    return df

def weekly_bias(latest_net: float, prev_net: float) -> str:
    if pd.isna(prev_net):
        return 'Neutral'
    if latest_net > 0 and latest_net > prev_net:
        return 'Long'
    if latest_net < 0 and latest_net < prev_net:
        return 'Short'
    return 'Neutral'

def analyze_trends(df: pd.DataFrame) -> pd.DataFrame:
    df = compute_fields(df)
    out = []
    for pair in df['pair'].dropna().unique():
        for group in df['trader_group'].dropna().unique():
            dfg = df[(df['pair']==pair) & (df['trader_group']==group)].sort_values('date')
            if dfg.empty: 
                continue
            latest = dfg.iloc[-1]
            prev = dfg.iloc[-2] if len(dfg) > 1 else latest.copy()
            bias = weekly_bias(latest.get('net'), prev.get('net'))
            change = latest.get('net') - prev.get('net') if len(dfg) > 1 else 0
            out.append({
                'pair': pair,
                'trader_group': group,
                'latest_date': latest['date'].date() if pd.notna(latest['date']) else None,
                'net_latest': int(latest.get('net')) if pd.notna(latest.get('net')) else None,
                'net_prev': int(prev.get('net')) if pd.notna(prev.get('net')) else None,
                'net_change': int(change) if pd.notna(change) else None,
                'bias': bias
            })
    return pd.DataFrame(out)
