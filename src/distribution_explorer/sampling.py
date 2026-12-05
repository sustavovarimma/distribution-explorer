import numpy as np
from scipy.stats import chi2, norm, t, binom, geom, uniform


def generate(dist_name: str, size: int, random_state=None, **kwargs) -> np.ndarray:
    """
    Генерирует выборку из заданного распределения.
    """
    dist_name = dist_name.lower()

    if random_state is not None:
        rng = np.random.default_rng(seed=random_state)
    else:
        rng = None

    if dist_name == 'chi2':
        return chi2.rvs(size=size, random_state=rng, **kwargs)
    elif dist_name == 'norm':
        return norm.rvs(size=size, random_state=rng, **kwargs)
    elif dist_name == 't':
        return t.rvs(size=size, random_state=rng, **kwargs)
    elif dist_name == 'binom':
        return binom.rvs(size=size, random_state=rng, **kwargs)
    elif dist_name == 'geom':
        return geom.rvs(size=size, random_state=rng, **kwargs)
    elif dist_name == 'uniform':
        return uniform.rvs(size=size, random_state=rng, **kwargs)
    else:
        raise ValueError(f"Неизвестное распределение: '{dist_name}'.")