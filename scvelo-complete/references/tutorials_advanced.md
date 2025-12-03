# Scvelo-Complete - Tutorials Advanced

**Pages:** 2

---

## RNA velocity: Current challenges and future perspectives — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/perspectives/Perspectives.html

**Contents:**
- RNA velocity: Current challenges and future perspectives
- Multiple kinetic regimes in Dentate Gyrus
  - Dentate Gyrus I
  - Dentate Gyrus II
- Transcriptional in erythroid lineage
  - Mouse gastrulation
- Mature cell types in PBMCs
  - PBMCs
  - Simulated data with mature states
- Direction reversal in hematopoiesis due to time-dependent rates
  - Simulated data with time-dependent rates

This notebooks is complementary to Bergen et al. (2021), RNA velocity: Current challenges and future perspectives.

The following examples are provided to discuss potential pitfalls:

multiple kinetics in Dentate Gyrus

transcriptional boost in erythroid lineage

mature cell types in PBMCs

In the manuscript, for each example, we provide guidance on how the ensuing challenges may be addressed. ***

As described in the seminal works (La Manno et al, 2018; Bergen et al, 2020), some genes show multiple kinetic regimes across subpopulations and lineages (Fig. 2a). These can be governed by variations in kinetic rates, and manifest as multiple trajectories in phase space. Additionally, we frequently find subpopulations to show a straight line in phase portraits since the expression kinetics is only partially observed. This lack of curvature challenges current models when determining whether an up- or down-regulation should be fit. In fact, the lack of curvature reveals another fundamental assumption for extracting dynamic information from spliced and unspliced abundances: The expression kinetics must be sufficiently observed and occur on a comparable time scale as the differentiation process. A timescale mismatch would lead to phase portraits showing a noisy blob or a straight line rather than an interpretable curvature.

Proposed Solution: State-dependent rates, multi-modal omics (see mannuscript).

Reproducing Suppl. Fig. 7 from La Manno et al. (Nature, 2018).

Reproducing Suppl. Fig. 11 from Bergen et al. (Nature Biotech, 2020).

As recently shown in mouse gastrulation (Barile et al, 2020), a boost in expression has been observed in erythroid maturation, possibly induced by a change in transcription rate (Fig. 2b). Interestingly, we made the same observation in human bone marrow CD34+ hematopoietic cells (Setty et al, 2019). This up-regulating boost in expression would incorrectly yield negative velocity estimates indicating down-regulation.

Proposed Solution: State/time-variable rates, multivariate models (see manuscript).

Reproducing Fig. 3 from Barile et al. (BioRxiv, 2021).

#### Human CD3datasets bone marrow Data from Setty et al. (Nature Biotech, 2019).

We examined erroneously inferred directions in mature cell types in PBMCs (Zheng et al, 2017), where we would not have expected any explicit cell type transition. To confirm that these directions indeed arise from distorted estimates and their projection, we show that the directions were also inferred even if using three top-likelihood selected genes only (NKG7, IGHM, GNLY) all of which show noisy phase portraits without any indication of cell type transitions. Hence, the unexpected projected directions are likely due to velocities being estimated independently of noise levels and uncertainty in estimates not being propagated into the projection. A simulation of mature cell types further supports the possibility of false projections as projected arrows are obtained that are not seen in the ground-truth vector field (Fig. 2c).

Proposed Solution: Stochastic models, multi-modal omics (see manuscript).

Data from Zheng et al. (Nature Comm., 2017).

to emulate results from PBMCs

Finally, we investigated potential issues in hematopoiesis, using cord blood CD34+ cells (unpublished data), where we obtain a direction reversal from what is biologically expected. Using simulated data, we show that reversed directions in the projected arrows can be explained by time-dependent degradation rates (Fig. 2d).

© Copyright 2024, Theislab.

**Examples:**

Example 1 (python):
```python
import numpy as np
import pandas as pd
import scvelo as scv
```

Example 2 (unknown):
```unknown
%load_ext autoreload
%autoreload 2
```

Example 3 (unknown):
```unknown
scv.set_figure_params(dpi=100, fontsize=16, facecolor='none')  # set dpi=200 to generate high-res figures
scv.settings.verbosity = 1  # set to 3 to see more information
scv.logging.print_version()
```

Example 4 (unknown):
```unknown
Running scvelo 0.2.4.dev56+g12a5e9c (python 3.8.0) on 2021-08-25 08:29.
```

Example 5 (python):
```python
adata = scv.datasets.dentategyrus_lamanno()
scv.pl.scatter(adata, legend_fontsize=12, legend_align_text=True, title='', save='DG_large.png')
```

Example 6 (unknown):
```unknown
Variable names are not unique. To make them unique, call `.var_names_make_unique`.
```

Example 7 (unknown):
```unknown
saving figure to file ./figures/scvelo_DG_large.png
```

Example 8 (python):
```python
var_names = ['Ntrk2', 'Meg3', 'Syngr1']

scv.pp.filter_and_normalize(adata, min_shared_counts=30, n_top_genes=2000, retain_genes=var_names)
scv.pp.moments(adata, n_neighbors=100)
scv.tl.velocity(adata)
```

Example 9 (python):
```python
kwargs = dict(linecolor='orange', s=30, linewidth=2, frameon='artist', dpi=80)
scv.pl.scatter(adata, basis=['tsne'] + var_names, vkey='velocity', **kwargs)
```

Example 10 (python):
```python
adata = scv.datasets.dentategyrus()
scv.pl.scatter(adata, legend_fontsize=12, legend_align_text=True, title='')
```

Example 11 (python):
```python
scv.pp.filter_and_normalize(adata, min_shared_counts=30, n_top_genes=2000)
scv.pp.moments(adata, n_neighbors=30)

var_names = ['Tmsb10', 'Fam155a', 'Hn1']
scv.tl.differential_kinetic_test(adata, var_names=var_names, groupby='clusters')
```

Example 12 (unknown):
```unknown
<scvelo.tools.dynamical_model.DynamicsRecovery at 0x7fbdcef7daf0>
```

Example 13 (python):
```python
kwargs = dict(s=60, linewidth=3, add_linfit=True, frameon='artist')
scv.pl.scatter(adata, basis=['umap'] + var_names, add_outline='fit_diff_kinetics', dpi=80, **kwargs)

scv.get_df(adata[:, var_names], ['fit_diff_kinetics', 'fit_pval_kinetics'], precision=2)
```

Example 14 (python):
```python
adata = scv.datasets.gastrulation_erythroid()
scv.pl.scatter(adata, c='celltype', s=30, legend_align_text=True, legend_fontsize=12, title='')
```

Example 15 (python):
```python
scv.pp.filter_and_normalize(adata, min_shared_counts=30, n_top_genes=2000)
scv.pp.moments(adata)
scv.tl.velocity(adata)
```

Example 16 (python):
```python
var_names = ['umap', 'Smim1', 'Hba-x']
scv.pl.scatter(adata, basis=var_names, c='celltype', vkey='velocity', frameon='artist', s=40, dpi=80)
```

Example 17 (python):
```python
adata = scv.datasets.bonemarrow()
scv.pl.scatter(
    adata, c=['clusters', 'palantir_pseudotime'], cmap='gnuplot', legend_align_text=True, legend_loc='on data', s=50
)
```

Example 18 (python):
```python
scv.pp.filter_and_normalize(adata, min_shared_counts=30, n_top_genes=2000)
scv.pp.moments(adata)
scv.tl.velocity(adata)
```

Example 19 (python):
```python
scv.pl.scatter(adata, basis=['KLF1', 'HBB'], vkey='velocity', s=60, linewidth=1.5, frameon='artist', dpi=80)
```

Example 20 (python):
```python
adata = scv.datasets.pbmc68k()
scv.pp.remove_duplicate_cells(adata)
adata.obsm["X_tsne"][:, 0] *= -1
```

Example 21 (python):
```python
scv.pp.filter_and_normalize(adata, min_shared_counts=30, n_top_genes=2000)
scv.pp.moments(adata)
scv.tl.velocity(adata)
```

Example 22 (python):
```python
scv.tl.recover_dynamics(adata, n_jobs=-1)
```

Example 23 (python):
```python
top_genes = adata.var['fit_likelihood'].sort_values(ascending=False).index
scv.pl.scatter(adata, basis=top_genes[:3], vkey='velocity', c='celltype', ncols=5, s=30, linewidth=2, frameon='artist', dpi=80)
```

Example 24 (python):
```python
scv.tl.velocity_graph(adata, gene_subset=top_genes[:3], n_jobs=-1)
scv.tl.velocity_embedding(adata)
```

Example 25 (python):
```python
adata.layers['velocity_with_noise'] = adata.layers['velocity'] + np.random.normal(adata.layers['velocity'], scale=adata.layers['Ms'].std(0))

scv.tl.velocity_graph(adata, gene_subset=top_genes[:3], vkey='velocity_with_noise', n_jobs=-1)
scv.tl.velocity_embedding(adata, vkey='velocity_with_noise', autoscale=False)
```

Example 26 (python):
```python
scv.pl.scatter(adata, c='celltype', s=30, legend_fontsize=12, legend_align_text=True, title='')
```

Example 27 (python):
```python
gs = scv.pl.gridspec(2)

kwargs = dict(color='celltype', density=.8, add_margin=.1, alpha=.02, min_mass=3.5, add_outline=True, frameon=False)
scv.pl.velocity_embedding_stream(adata, vkey='velocity_with_noise', legend_loc='none', title='expected (PBMC)', ax=gs[0], **kwargs)
scv.pl.velocity_embedding_stream(adata, linewidth=1.5, legend_loc='right', title='estimated (PBMC)', ax=gs[1], **kwargs)
```

Example 28 (python):
```python
adata = scv.datasets.simulation(n_obs=500, n_vars=10, t_max=25, alpha=5, beta=.3, gamma=.5, noise_level=10)
scv.pp.pca(adata)
scv.tl.velocity(adata)
scv.pl.scatter(adata, basis=adata.var_names[:3], s=300, c='true_t', use_raw=True, frameon='artist', colorbar=False, title='', linewidth=2, dpi=80)

adata.var['velocity_genes'] = True
scv.tl.velocity_graph(adata)

gs = scv.pl.gridspec(2)

kwargs = dict(linewidth=1.5, density=.8, color='true_t', frameon=False, add_margin=.1, alpha=.1, min_mass=3.5, add_outline=True, outline_width=(.02, .02))
V = adata.var['true_beta'].values * adata.layers['unspliced'] - adata.var['true_gamma'].values * adata.layers['spliced']

scv.pl.velocity_embedding_stream(adata, V=V, basis='pca', title='true', ax=gs[0], **kwargs)
scv.pl.velocity_embedding_stream(adata, basis='pca', title='estimated', ax=gs[1], **kwargs)
```

Example 29 (unknown):
```unknown
WARNING: You seem to have very low signal in splicing dynamics.
The correlation threshold has been reduced to -5.4128.
Please be cautious when interpreting results.
WARNING: Too few genes are selected as velocity genes. Consider setting a lower threshold for min_r2 or min_likelihood.
```

Example 30 (python):
```python
# simulate data with constant rate
adata = scv.datasets.simulation(n_obs=500, n_vars=10, t_max=25, alpha=5, beta=.3, gamma=.5, noise_level=.8)
scv.pp.pca(adata)
scv.tl.velocity(adata)

# simulate data with time-dep rate
n_obs = 500
alpha = [5] * 30
gamma = [.5] * 30

# three genes with time-dependent rates
tnew = np.linspace(.1, 5, num=n_obs)
gamma_t = 5 * (1 - np.exp(-.3*tnew))
for i in [0,1,5]:
    alpha[i] = 30
    gamma[i] = gamma_t

adata_t = scv.datasets.simulation(n_obs=n_obs, n_vars=30, t_max=25, alpha=alpha, beta=.3, gamma=gamma, noise_level=.8)

scv.pp.moments(adata_t)
scv.tl.velocity(adata_t)
```

Example 31 (python):
```python
gs = scv.pl.gridspec()

kwargs = dict(c='true_t', cmap='viridis', s=150, use_raw=True, frameon='artist', dpi=80)
scv.pl.scatter(adata, basis=adata.var_names[5], ax=gs[0], title='constant rate', **kwargs)
scv.pl.scatter(adata_t, basis=adata.var_names[5], ax=gs[1], title='time-dep. rate', **kwargs)

adata_t.obs['gamma'] = .5
adata_t.obs['gamma_t'] = gamma_t
kwargs = dict(xlabel='simulated time', ylabel='gamma', title=['constant rate', 'time-dep. rate'])
scv.pl.scatter(adata_t, x='true_t', y=['gamma', 'gamma_t'], frameon='lb', dpi=80, **kwargs)
```

Example 32 (python):
```python
adata.var['velocity_genes'] = True
scv.tl.velocity_graph(adata)

adata_t.var['velocity_genes'] = True
scv.tl.velocity_graph(adata_t)

gs = scv.pl.gridspec(2)
adata_t.obsm['X_pca'] = adata.obsm['X_pca']
kwargs = dict(linewidth=1.5, density=.8, color='true_t', frameon=False, cmap='viridis', add_margin=.1, alpha=.1)
scv.pl.velocity_embedding_stream(adata, basis='pca', show=False, title='true velocity with constant rates', **kwargs, ax=gs[0])
scv.pl.velocity_embedding_stream(adata_t, basis='pca', title='est. velocity with time-dep. rates', **kwargs, ax=gs[1])
```

---

## RNA velocity: Analysis of kinetics parameters — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/perspectives/Perspectives_parameters.html

**Contents:**
- RNA velocity: Analysis of kinetics parameters
- Simulations with varying kinetic rate parameters
- Kinetic signal (overall curvature) with time-dependent rates

This notebooks is complementary to Bergen et al. (2021), RNA velocity: Current challenges and future perspectives, and provides several insights on applicability of RNA velocity when kinetic parameters are time-dependent.

varying transcription rate \(\alpha\) (increasing from l to r)

varying splicing rate \(\beta\) (increasing from l to r)

varying degradation rate \(\gamma\) (increasing from l to r)

varying \(\beta\) and \(\gamma\) simulatenously (increasing at same scale from l to r)

varying all three kinetic rate parameters (increasing at same scale from l to r)

varying the ratio \(\frac{\beta}{\gamma+\beta}\) = {[0.14 0.31 0.52 0.73]}

© Copyright 2024, Theislab.

**Examples:**

Example 1 (python):
```python
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import scvelo as scv

from IPython.display import Markdown, display
def printmd(string):
    display(Markdown(string))
```

Example 2 (unknown):
```unknown
%load_ext autoreload
%autoreload 2
```

Example 3 (unknown):
```unknown
scv.set_figure_params(dpi=60, fontsize=16, facecolor='none')  # set dpi=200 to generate high-res figures
scv.settings.verbosity = 0  # set to 3 to see more information
scv.logging.print_version()
```

Example 4 (unknown):
```unknown
Running scvelo 0.2.4.dev55+g8922e7d (python 3.8.0) on 2021-08-24 18:33.
```

Example 5 (python):
```python
from scvelo.datasets import simulation

plt_kwargs = dict(
    vkey='true_dynamics',
    use_raw=True,
    linewidth=8,
    frameon='artist',
    title='',
    c='true_t',
    cmap='gnuplot',
    colorbar=False,
    wspace=0,
    figsize=(4,3),
)

n_obs, n_vars = 500, 20
sim_kwargs = dict(n_obs=n_obs, n_vars=n_vars, switches=1, noise_level=1)

def plot_scatter(adata, var_names):
    scv.pp.neighbors(adata)
    scv.tl.velocity(adata, use_raw=True)
    scv.pl.scatter(adata, adata.var_names[[1, 2, 5, -1]], **plt_kwargs)


# varying alpha
printmd(r'varying transcription rate $\alpha$ (increasing from l to r)')
f = np.linspace(1, 35, n_vars)
adata = simulation(t_max=25, alpha=f*5, beta=.2, gamma=.1, **sim_kwargs)
plot_scatter(adata, adata.var_names[[1, 2, 5, -1]])


# varying beta
printmd(r'varying splicing rate $\beta$ (increasing from l to r)')
f = np.linspace(0.2, 5, n_vars)
adata = simulation(t_max=20, alpha=5, beta=f*.2, gamma=.1, **sim_kwargs)
plot_scatter(adata, adata.var_names[[1,3,6,10]])


# varying gamma
printmd(r'varying degradation rate $\gamma$ (increasing from l to r)')
f = np.linspace(0.5, 5, n_vars)
adata = simulation(t_max=20, alpha=5, beta=.2, gamma=f*.1, **sim_kwargs)
plot_scatter(adata, adata.var_names[[1,5,10,15]])


# varying beta and gamma
printmd(r'varying $\beta$ and $\gamma$ simulatenously (increasing at same scale from l to r)')
f = np.linspace(1, 20, n_vars)
adata = simulation(t_max=15, alpha=5, beta=f*.2, gamma=f*.1, **sim_kwargs)
plot_scatter(adata, adata.var_names[[1, 2, 5, -1]])


# varying alpha, beta and gamma simulatenously
printmd('varying all three kinetic rate parameters (increasing at same scale from l to r)')
f = np.linspace(1, 35, n_vars)
adata = simulation(t_max=15, alpha=f*5, beta=f*.2, gamma=f*.1, **sim_kwargs)
plot_scatter(adata, adata.var_names[[1, 2, 5, -1]])
```

Example 6 (python):
```python
plt_kwargs = dict(
    vkey='true_dynamics',
    use_raw=True,
    linewidth=5,
    linecolor='black',
    alpha=.2,
    add_outline=True,
    frameon=False,
    title='',
    c='true_t',
    cmap='RdBu',
    colorbar=False,
    wspace=0,
    figsize=(4,3),
)

alpha = 5
beta = .15
f = np.linspace(.1, .9, 20)
gamma = beta * (1 / f - 1)  # so that the ratio beta/(gamma+beta) constantly increases.

adata = scv.datasets.simulation(n_obs=2000, n_vars=len(f), t_max=100, switches=.5, alpha=alpha, beta=beta, gamma=gamma, noise_level=.8)
scv.pp.neighbors(adata)
scv.tl.velocity(adata, use_raw=True)

printmd(r'varying the ratio $\frac{\beta}{\gamma+\beta}$ = {%s}' % np.round((beta/(gamma + beta))[[1, 5, 10, 15]], 2))
scv.pl.scatter(adata, adata.var_names[[1, 5, 10, 15]], **plt_kwargs)
```

Example 7 (python):
```python
from scipy.integrate import odeint, quad
cmap = matplotlib.cm.get_cmap('magma')

import numpy as np
exp = np.exp

a, b, c, d, l = 2, .3, .2, .25, .5
t = np.linspace(0,100, num=1000)

def model(z, t, alpha, b, c, d, l):
    if np.isinf(l):
        l = 1e8
    a, u, s = z
    a = alpha
    dadt = 0  # sol: a = alpha
    dudt = a - b * u
    dsdt = d * u - c * s
    dzdt = [dadt,dudt,dsdt]
    return dzdt

def model_alpha(z, t, alpha, b, c, d, l):
    if np.isinf(l):
        l = 1e8
    a, u, s = z
    dadt = l*(alpha - a)  # sol: a(t) = a0 * exp(-l*t) + alpha * (1 - exp(-l*t))
    dudt = a - b * u
    dsdt = d * u - c * s
    dzdt = [dadt,dudt,dsdt]
    return dzdt

def model_beta(z, t, a, beta, c, d, l):
    if np.isinf(l):
        l = 1e6
    b, u, s = z
    dbdt = l*(beta - b)  # sol: b(t) = b0 * exp(-l*t) + beta * (1 - exp(-l*t))
    dudt = a - b * u
    dsdt = b/beta*d * u - c * s
    dzdt = [dbdt,dudt,dsdt]
    return dzdt

def model_gamma(z, t, a, b, gamma, d, l):
    l = 1e8 if np.isinf(l) else l
    c, u, s = z
    dcdt = l*(gamma - c)  # sol: c(t) = c0 * exp(-l*t) + gamma * (1 - exp(-l*t))
    dudt = a - b * u
    dsdt = d * u - c * s
    dzdt = [dcdt,dudt,dsdt]
    return dzdt

def unspliced(t, l):  # solution for time-variable a(t) = alpha * (1 - exp(-l*t))
    return a/b*(1-exp(-b*t)) + a/(l-b)*(exp(-l*t)-exp(-b*t))

def spliced(t, l):    # solution for time-variable a(t) = alpha * (1 - exp(-l*t))
    return (a*d)/(b*c)*(1-exp(-c*t)) + (d*a)/(b*(c-b))*(exp(-c*t)-exp(-b*t)) + (a*d)/(l-b) * ((exp(-c*t)-exp(-b*t))/(c-b)-(exp(-c*t)-exp(-l*t))/(c-l))

def kinetic_signal_ode(l, b, c):
    def integrand(t):  # integral of: residual * ds/dt dt, where residual = u - c/d * s
        u = a/b*(1-exp(-b*t)) + a/(l-b)*(exp(-l*t)-exp(-b*t))
        s = (a*d)/(b*c)*(1-exp(-c*t)) + (d*a)/(b*(c-b))*(exp(-c*t)-exp(-b*t)) + (a*d)/(l-b) * ((exp(-c*t)-exp(-b*t))/(c-b)-(exp(-c*t)-exp(-l*t))/(c-l))
        resi = u - c/d * s
        dsdt = d * u - c * s
        return resi * dsdt
    return quad(integrand, 0, np.infty)[0]

def kinetic_signal(l, b, c):  # closed form solution of `kinetic_signal_ode`
    c_const = .5 * a/b * (d*a)/(b*c) * (b/(c+b))
    c_lamda = 1 - (b*c)/((l+c)*(l+b))
    return c_const * c_lamda

sol_ode = kinetic_signal_ode(l, b, c)
sol_exact = kinetic_signal(l, b, c)

# check that the exact and ODE solution are the same
print(np.round(sol_ode, 6), np.round(sol_exact, 6))
```

Example 8 (unknown):
```unknown
14.880952 14.880952
```

Example 9 (python):
```python
# varying beta and gamma
a, b, c, d, l = 2, .8, .2, .25, np.infty

f = np.linspace(.1, .9, 5)
gamma = (b * (1 / f - 1))[::-1]  # so that the ratio beta/(gamma+beta) linearly increases.

z0 = [0,0,0]
for i, c in enumerate(gamma):
    z = odeint(model, z0, t, args=(a, b, c, d, l))
    alpha, u, s = z.T
    u /= np.max(u)
    s /= np.max(s)
    plt.plot(s, u, c=cmap((i+.2)/(len(gamma)-.1)), linewidth=2.5)
plt.legend([r"$\beta'={%s}$" %r for r in np.round(b/(b+gamma), 1)])
plt.title(r"varying the ratio $\beta'=\frac{\beta}{\beta+\gamma}$")
plt.xlabel('spliced')
plt.ylabel('unspliced')
plt.plot([0, 1],[0, 1], '--', c='grey', )

plt.show()
```

Example 10 (python):
```python
# varying the timescale parameter
gs = scv.pl.gridspec(4)
ax1 = plt.subplot(gs[0])
ax2 = plt.subplot(gs[1])
ax3 = plt.subplot(gs[2])
ax4 = plt.subplot(gs[3])

a, b, c, d, l = 2, .8, .2, .25, .5
t = np.linspace(0.05,100, num=1000)

z0 = [0,0,0]
l_vals = [0.01, 0.1, 0.25, 0.5, np.infty][::-1]


for i, l in enumerate(l_vals):
    z = odeint(model_alpha, z0, t, args=(a, b, c, d, l))
    alpha, u, s = z.T
    u /= np.max(u)
    s /= np.max(s)
    ax1.plot(s, u, c=cmap((i+.2)/(len(l_vals)-.1)), linewidth=2.5)

    ax3.plot(t, alpha, c=cmap((i+.2)/(len(l_vals)-.1)), linewidth=2.5)

ax1.plot([0, 1],[0, 1], '--', c='grey', )

l_vals_legend = ["\infty" if np.isinf(l) else l for l in l_vals]
ax1.legend([fr'$\lambda_\alpha={l}$' for l in l_vals_legend])
ax1.set_title('with ode solution')
ax1.set_xlabel('spliced')
ax1.set_ylabel('unspliced')

for i, l in enumerate(l_vals):
    u = unspliced(t, l)
    s = spliced(t, l)
    u /= np.max(u)
    s /= np.max(s)
    ax2.plot(s, u, c=cmap((i+.2)/(len(l_vals)-.1)), linewidth=2.5)

ax2.plot([0, 1],[0, 1], '--', c='grey', )

l_vals_legend = ["\infty" if np.isinf(l) else l for l in l_vals]
ax2.legend([fr'$\lambda_\alpha={l}$' for l in l_vals_legend])
ax2.set_title('with exact solution')
ax2.set_xlabel('spliced')
ax2.set_ylabel('unspliced')

ax3.set_title(r'$\alpha(t) = \alpha (1-e^{-\lambda_\alpha t})$')
ax3.set_xlabel(r'$t$')
ax3.set_ylabel(r'$\alpha(t)$')
ax3.set_xscale('log')
ticks = [0.01, 0.1, 1, 10]
ax3.set_xticks(ticks)
ax3.get_xaxis().set_major_formatter(matplotlib.ticker.FixedFormatter(ticks))

scale = np.linspace(0, 10, num=10000)
ax4.plot(scale, kinetic_signal(scale, b, c), c='k', linewidth=2.5)
ax4.set_xscale('log')

ticks = [0.01, 0.1, 1, 10]
ax4.set_xticks(ticks)
ax4.get_xaxis().set_major_formatter(matplotlib.ticker.FixedFormatter(ticks))

ax4.set_xlabel(r'$\lambda_\alpha$')
ax4.set_ylabel('signal')
plt.show()
```

Example 11 (python):
```python
gs = scv.pl.gridspec(2)
ax = plt.subplot(gs[0])
ax2 = plt.subplot(gs[1])

a, b, c, d, l = 2, .5, .2, .25, .5
t = np.linspace(0,20, num=1000)

b = 1
z0 = [.05,0,0]  # beta increasing from 1 to 5.
l_vals = [.5, 1, 2, np.infty][::-1]
for i, l in enumerate(l_vals):
    z = odeint(model_beta, z0, t, args=(a, b, c, d, l))
    beta_inc, u, s = z.T
    s /= np.max(s)
    u /= u[np.argmax(s)]
    ax.plot(s, u, c=cmap((i+.2)/(len(l_vals)-.1)), linewidth=2.5)
    ax2.plot(t, beta_inc, c=cmap((i+.2)/(len(l_vals)-.1)), linewidth=2.5)

l_vals_legend = ["\infty" if np.isinf(l) else l for l in l_vals]

b = .05
z0 = [1,0,0]   # beta decreasing from 5 to 1.
for i, l in enumerate(l_vals):
    z = odeint(model_beta, z0, t, args=(a, b, c, d, l))
    beta_dec, u, s = z.T
    u /= np.max(u)
    s /= s[np.argmax(u)]
    ax.plot(s, u, '--', c=cmap((i+.2)/(len(l_vals)-.1)), linewidth=2.5)
    ax2.plot(t, beta_dec, '--', c=cmap((i+.2)/(len(l_vals)-.1)), linewidth=2.5)

ax.plot([0, 1],[0, 1], '--', c='grey', )

ax.set_title(r'phase portrait at time-dependent $\beta$')
ax.set_xlabel('spliced')
ax.set_ylabel('unspliced')



ax2.set_title('time-dependent splicing rate')
ax2.set_xlabel(r'$t$')
ax2.set_ylabel(r'$\beta$')
ax2.set_xscale('log')

ticks = [0.1, 1, 10]
ax2.set_xticks(ticks)
ax2.get_xaxis().set_major_formatter(matplotlib.ticker.FixedFormatter(ticks))

l_vals_legend = ["\infty" if np.isinf(l) else l for l in l_vals]
ax2.legend([fr'$\lambda_\beta={l}$' for l in l_vals_legend], bbox_to_anchor=(1.05, 0.5), loc=2, borderaxespad=0.)


plt.show()

print('Decreasing (solid) and increasing (dashed) splicing rate.')
```

Example 12 (unknown):
```unknown
Decreasing (solid) and increasing (dashed) splicing rate.
```

Example 13 (python):
```python
gs = scv.pl.gridspec(2)
ax = plt.subplot(gs[0])
ax2 = plt.subplot(gs[1])

a, b, c, d, l = 2, .8, .2, .25, .5
t = np.linspace(0, 20, num=1000)

c = 5
z0 = [.5,0,0]  # gamma increasing from 1 to 5.
l_vals = [.5, 1, 2, np.infty][::-1]
for i, l in enumerate(l_vals):
    z = odeint(model_gamma, z0, t, args=(a, b, c, d, l))
    gamma_inc, u, s = z.T
    u /= np.max(u)
    s /= s[np.argmax(u)]
    ax.plot(s, u, c=cmap((i+.2)/(len(l_vals)-.1)), linewidth=2.5)
    ax2.plot(t, gamma_inc, c=cmap((i+.2)/(len(l_vals)-.1)), linewidth=2.5)

l_vals_legend = ["\infty" if np.isinf(l) else l for l in l_vals]

c = .5
z0 = [5,0,0]   # gamma decreasing from 5 to 1.
l_vals = [.5, 1, 2, np.infty][::-1]
for i, l in enumerate(l_vals):
    z = odeint(model_gamma, z0, t, args=(a, b, c, d, l))
    gamma_dec, u, s = z.T
    u /= np.max(u)
    s /= s[np.argmax(u)]
    ax.plot(s, u, '--', c=cmap((i+.2)/(len(l_vals)-.1)), linewidth=2.5)
    ax2.plot(t, gamma_dec, '--', c=cmap((i+.2)/(len(l_vals)-.1)), linewidth=2.5)

ax.plot([0, 1],[0, 1], '--', c='grey', )

ax.set_title('time-dependent degradation rate')
ax.set_xlabel('spliced')
ax.set_ylabel('unspliced')

ax2.set_title(r'phase portraits at time-dependent $\gamma$')
ax2.set_xlabel(r'$t$')
ax2.set_ylabel(r'$\gamma$')
ax2.set_xscale('log')

ticks = [0.1, 1, 10]
ax2.set_xticks(ticks)
ax2.get_xaxis().set_major_formatter(matplotlib.ticker.FixedFormatter(ticks))

l_vals_legend = ["\infty" if np.isinf(l) else l for l in l_vals]
ax2.legend([fr'$\lambda_\gamma={l}$' for l in l_vals_legend], bbox_to_anchor=(1.05, 0.5), loc=2, borderaxespad=0.)


plt.show()

print('Increasing (solid) and decreasing (dashed) degradation rate.')
```

Example 14 (unknown):
```unknown
Increasing (solid) and decreasing (dashed) degradation rate.
```

Example 15 (python):
```python
gs = scv.pl.gridspec(3)
ax1 = plt.subplot(gs[0])
ax2 = plt.subplot(gs[1])
ax3 = plt.subplot(gs[2])

a, b, c, d, l = 2, .5, .2, .25, .5
t = np.linspace(0,10, num=1000)

z0 = [0,0,0]
z1 = odeint(model, z0, t[:800], args=(a, b, c, d, l))
alpha1, u1, s1 = z1.T

z0 = [0, u1.max(), s1.max()]
z2 = odeint(model, z0, t[:200], args=(a*2, b, c, d, l))
alpha2, u2, s2 = z2.T

ax1.plot(s1, u1, c='k', linewidth=3)
ax1.plot(s2, u2, c='coral', linewidth=3)


z0 = [0,0,0]
z1 = odeint(model, z0, t[:800], args=(a, b, c, d, l))
alpha1, u1, s1 = z1.T

z0 = [b, u1.max(), s1.max()]
z2 = odeint(model_beta, z0, t[:1000], args=(a, b/1.3, c, d/1.3, .5))
alpha2, u2, s2 = z2.T

ax2.plot(s1, u1, c='k', linewidth=3)
ax2.plot(s2, u2, c='coral', linewidth=3)


z0 = [0,0,0]
z1 = odeint(model, z0, t[:400], args=(a, b, c, d, l))
alpha1, u1, s1 = z1.T

z0 = [c, u1.max(), s1.max()]
z2 = odeint(model, z0, t[:1000], args=(a, b, c*2, d, .1))
alpha2, u2, s2 = z2.T

ax3.plot(s1, u1, c='k', linewidth=3)
ax3.plot(s2, u2, c='coral', linewidth=3)


ax1.set_title(r'step-wise increase in $\alpha$')
ax2.set_title(r'gradual decrease in $\beta$')
ax3.set_title(r'gradual increase in $\gamma$')

for ax in [ax1, ax2, ax3]:
    ax.set_ylabel('unspliced')
    ax.set_xlabel('spliced')

plt.show()
```

---
