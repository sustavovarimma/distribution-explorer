import numpy as np
from scipy.stats import kstest


def ks_test(sample: np.ndarray, dist_name: str, **kwargs):
    """
    Проводит критерий согласия Колмогорова-Смирнова.
    """
    dist_name = dist_name.lower()
    res = kstest(sample, dist_name, args=tuple(kwargs.values()))
    print(f"KS-тест для {dist_name}: statistic = {res.statistic:.4f}, p-value = {res.pvalue:.4f}")

    if res.pvalue > 0.05:
        print("→ Нет оснований отвергнуть гипотезу о согласии (p > 0.05)")
    else:
        print("→ Гипотеза о согласии отвергается (p <= 0.05)")

    return res.statistic, res.pvalue


def compare_moments(sample: np.ndarray, dist_name: str, **kwargs):
    """
    Сравнивает эмпирические и теоретические моменты.
    """
    print(f"\nСравнение моментов для {dist_name}:")
    print(f"  Эмпирическое среднее:  {sample.mean():.3f}")
    print(f"  Эмпирическая дисперсия: {sample.var(ddof=1):.3f}")

    if dist_name.lower() == 'chi2':
        df = kwargs.get('df')
        if df:
            print(f"  Теоретическое среднее: {df}")
            print(f"  Теоретическая дисперсия: {2 * df}")