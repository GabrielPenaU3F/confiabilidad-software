import numpy as np
from matplotlib import pyplot as plt, rc

from src.data.data_repository import DataRepository
from src.domain.fitters.model_fitter import ModelFitter
from src.domain.models.barraza_contagion.barraza_contagion_estimator import BarrazaContagionEstimator

rc('font', **{'family': 'serif', 'serif': ['Arial']})
plt.rcParams['pdf.fonttype'] = 42

filename = 'E:/Universidad/Investigación/Trabajos del grupo/Paper Review - Applications 2022/figs/agile_mtbf.pdf'

ttf_fitter = ModelFitter()
estimator = BarrazaContagionEstimator()
fit = ttf_fitter.fit('barraza-contagion', 'agile-n1')
mtbf = fit.get_all_mtbf()

data = DataRepository.provide_project_data('agile-n1')
project_title = data.get_project_title()
real_tbf = data.get_time_between_failures()
x = np.linspace(1, len(real_tbf), len(real_tbf))

fig, axes = plt.subplots(figsize=(12, 8))
axes.plot(x, real_tbf, linewidth=2, color='black', linestyle='--', label='Real data')
axes.plot(x, mtbf, linewidth=2, color='#0000A1', label='Mean time between failures')

axes.set_xlabel('Failure', fontsize=32, labelpad=15)
axes.set_ylabel('MTBF (days)', fontsize=32, labelpad=15)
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
fig.savefig(filename, dpi=600)
