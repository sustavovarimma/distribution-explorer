import numpy as np
import pytest
from distribution_explorer.sampling import generate

def test_sample_size():
    """Проверяем, что размер выборки соответствует заданному."""
    sample = generate("norm", size=100)
    assert len(sample) == 100

def test_reproducibility():
    """Проверяем, что при одинаковом random_state выборки совпадают."""
    sample1 = generate("chi2", size=50, df=5, random_state=42)
    sample2 = generate("chi2", size=50, df=5, random_state=42)
    np.testing.assert_array_equal(sample1, sample2)

def test_unknown_distribution():
    """Проверяем, что при неизвестном распределении вызывается ошибка."""
    with pytest.raises(ValueError, match="Неизвестное распределение"):
        generate("unknown_dist", size=10)

def test_norm_mean():
    """Проверяем, что среднее нормального распределения близко к loc."""
    sample = generate("norm", size=10000, loc=10, scale=2, random_state=1)
    assert abs(sample.mean() - 10) < 0.2