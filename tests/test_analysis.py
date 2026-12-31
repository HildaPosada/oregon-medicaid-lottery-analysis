"""Synthetic unit tests; fabricated data are not study observations or results."""
import numpy as np
import pandas as pd
import pytest
from src.analysis import validate_frame, intent_to_treat, coverage_iv

def toy_data():
    rng = np.random.default_rng(712)
    n = 240
    assignment = np.tile([0, 1], n // 2)
    covered = np.where(assignment == 1, rng.binomial(1, .75, n), rng.binomial(1, .2, n))
    visits = rng.poisson(.5 + covered*.4)
    return pd.DataFrame({'assignment': assignment, 'covered': covered, 'visits': visits,
        'any_ed': (visits > 0).astype(int), 'household_size': np.tile([1, 2, 3], n // 3),
        'household_id': np.arange(n)})

def test_invalid_missing_data_fails_closed():
    d = toy_data(); d.loc[0, 'visits'] = np.nan
    with pytest.raises(ValueError, match='Missing values'): validate_frame(d)

def test_contradictory_visit_indicator_fails():
    d = toy_data(); d.loc[0, 'any_ed'] = 1 - d.loc[0, 'any_ed']
    with pytest.raises(ValueError, match='does not agree'): validate_frame(d)

def test_clustered_models_fit():
    d = toy_data(); itt = intent_to_treat(d, 'any_ed'); iv = coverage_iv(d, 'any_ed')
    assert np.isfinite(itt.params['assignment']) and np.isfinite(itt.bse['assignment'])
    assert np.isfinite(iv.params['covered']) and np.isfinite(iv.std_errors['covered'])
