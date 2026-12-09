from matplotlib import pyplot as plt, rc

from src.data.data_repository import DataRepository
from src.domain.fitters.model_fitter import ModelFitter
from src.domain.models.barraza_contagion.barraza_contagion_estimator import BarrazaContagionEstimator
from sklearn.metrics import r2_score

rc('font', **{'family': 'serif', 'serif': ['Arial']})
plt.rcParams['pdf.fonttype'] = 42

filename = 'E:/Universidad/Investigación/Trabajos del grupo/Paper Review - Applications 2022/figs/agile_mvf.pdf'

ttf_fitter = ModelFitter()
estimator = BarrazaContagionEstimator()
fit = ttf_fitter.fit('barraza-contagion', 'agile-n1')
lsq = fit.get_lsq_parameters()

data = DataRepository.provide_project_data('agile-n1')
project_title = data.get_project_title()
times = [0] + data.get_times()
cumulative_failures = [0] + data.get_cumulative_failures()
mvf = estimator.calculate_mean_failure_numbers(times, *lsq)

fig, axes = plt.subplots(figsize=(12, 8))
axes.plot(times, cumulative_failures, linewidth=2, color='black', linestyle='--', label='Real data')
axes.plot(times, mvf,
          linewidth=2, color='#B90502', label='Mean value function')

axes.set_xlabel('Time (days)', fontsize=32, labelpad=15)
axes.set_ylabel('Cumulative number of failures', fontsize=32, labelpad=15)
axes.tick_params(axis='y', which='major', labelsize=24)
axes.tick_params(axis='x', which='major', labelsize=20)
axes.patch.set_facecolor("#ffffff")
axes.patch.set_edgecolor('black')
axes.patch.set_linewidth('1')
axes.set_facecolor("#ffffff")
axes.grid(color='black', linestyle='--', linewidth=0.5, alpha=0.5)
axes.ticklabel_format(axis='x', style='plain', useMathText=True)
axes.grid(True, which="both")

axes.legend(prop={'size': 24})
fig.tight_layout()

plt.show()
rsq = r2_score(cumulative_failures, mvf)
print(rsq)
fig.savefig(filename, dpi=600)
