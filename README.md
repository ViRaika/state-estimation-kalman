# 1D State Estimation from First Principles

Dead reckoning vs. optimal estimation, derived without assuming any prior
knowledge of control theory, signal processing, or Bayesian filtering —
built entirely from **Strang Linear Algebra** + **Stat110 Probability**.

Full derivation, including the wrong turns along the way: [`paper/main.pdf`](paper/main.pdf)

---

## Two framings of the same project

**As a navigation / GNC problem:** dead reckoning accumulates drift from a
single bad velocity reading because there's no external correction. This
project derives, from scratch, the optimal way to fuse a propagated
estimate with a fresh noisy measurement — structurally identical to a
one-dimensional Kalman gain, arrived at independently.

**As a statistical modeling problem:** given two independent, unbiased,
differently-uncertain estimators of the same unknown, what's the
minimum-variance linear combination? This is a pure variance-minimization
argument over noisy observations — no different in spirit from combining
noisy estimates in any applied statistics setting.

## Result

$$
\alpha^\star = \frac{\mathrm{Var}(z_n)}{\mathrm{Var}(z_n) + \mathrm{Var}(x_{DR,n})}
$$

The weight on each estimate is proportional to the variance of the *other*
one. At $n=1$ both sources are equally uncertain, so $\alpha^\star = 0.5$.
As dead-reckoning drift grows, $\alpha^\star \to 0$ and the estimator
naturally abandons it in favor of fresh measurements.

## Figures

| | |
|---|---|
| ![position](figures/fig1_position.png) | ![residuals](figures/fig2_residuals.png) |
| ![variance](figures/fig3_variance.png) | ![alpha](figures/fig4_alpha.png) |

## Repo structure

```
state-estimation-kalman/
├── paper/
│   ├── main.tex          ← full derivation + process notes
│   └── main.pdf           ← compiled paper
├── figures/                ← individual PDF + PNG plots
├── src/
│   └── simulation.py       ← single source of truth, generates all figures
└── README.md
```

## Reproduce

```bash
pip install numpy matplotlib
python src/simulation.py
```

Regenerates all four figures into `figures/`.

## Prerequisites used (and deliberately not used)

**Used:** linear transformations and eigenvalues (Strang); linearity of
expectation, $\mathrm{Var}(aX)=a^2\mathrm{Var}(X)$, independence of sums of
random variables (Stat110); elementary kinematics.

**Not assumed:** control theory, Kalman filtering, Bayesian updating,
machine learning, optimization theory. The Kalman-gain-shaped result in
Section 4 of the paper falls out of variance minimization alone.

## Process notes

The paper's Section 6 documents the actual derivation path, including an
initial incorrect matrix guess (borrowed from a Fibonacci-style recurrence),
an early conflation of propagated vs. fresh measurement noise, and a sign
error in the optimal-weight derivation caught via an edge-case sanity check.
Kept intentionally, since the corrections are as much the point as the
final result.
