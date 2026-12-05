import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import chi2, norm


def plot_pdf_vs_hist(sample: np.ndarray, dist_name: str, ax=None, **kwargs):
    """
    Строит гистограмму выборки и накладывает теоретическую плотность (pdf).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=(8, 5))

    x_min, x_max = np.min(sample), np.max(sample)
    x = np.linspace(x_min, x_max, 200)

    if dist_name.lower() == 'chi2':
        pdf_vals = chi2.pdf(x, **kwargs)
    elif dist_name.lower() == 'norm':
        pdf_vals = norm.pdf(x, **kwargs)
    else:
        raise NotImplementedError(f"Pdf для '{dist_name}' пока не реализован.")

    ax.hist(sample, bins=30, density=True, histtype='stepfilled', alpha=0.3, label='Выборка')
    ax.plot(x, pdf_vals, 'r-', lw=2, label=f'Теория ({dist_name})')

    ax.set_xlabel('x')
    ax.set_ylabel('Плотность')
    ax.set_title(f'Сравнение: {dist_name}')
    ax.legend()
    return ax


def plot_multiple_pdfs(df_list: list, x_max: float = 30, ax=None):
    """
    Строит несколько плотностей хи-квадрат на одном графике для разных df.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=(8, 5))

    x = np.linspace(0, x_max, 200)
    for df in df_list:
        ax.plot(x, chi2.pdf(x, df=df), lw=2, label=f'df={df}')

    ax.set_xlabel('x')
    ax.set_ylabel('Плотность')
    ax.set_title('Плотность χ² при разных df')
    ax.legend()
    return ax