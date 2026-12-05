from distribution_explorer import generate, plot_pdf_vs_hist, ks_test, compare_moments
import matplotlib.pyplot as plt

# 1. Генерируем выборку (используем seed=42, чтобы результат повторялся)
sample = generate("chi2", size=1000, df=10, random_state=42)

# 2. Строим график
plot_pdf_vs_hist(sample, "chi2", df=10)
plt.show()

# 3. Тестируем
ks_test(sample, "chi2", df=10)
compare_moments(sample, "chi2", df=10)