import pytest
import pandas as pd
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from load_data import load_year, load_all

def test_load_single_year():
    df = load_year(2019)
    assert isinstance(df, pd.DataFrame)
    assert 'Score' in df.columns
    assert 'Country' in df.columns
    assert df['Year'].iloc[0] == 2019
    assert len(df) > 0

def test_load_all_years():
    df = load_all()
    assert set(df['Year'].unique()) == {2015, 2016, 2017, 2018, 2019}
    assert df['Score'].isnull().sum() == 0

def test_score_range():
    df = load_all()
    assert df['Score'].between(0, 10).all()