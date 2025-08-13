# Placeholder for live CFTC fetch/normalize
# In MVP, we rely on CSV upload or sample fallback.
import pandas as pd
from utils import project_path

def load_sample():
    return pd.read_csv(project_path('sample_data', 'cot_sample.csv'))
