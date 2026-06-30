import numpy as np
import matplotlib.pyplot as plt

# Initial Values
x0_true  = 0.0
v_true   = 1.0
dt       = 1.0
n_steps  = 100
sigma_x  = 1.0
sigma_v  = 0.05
SEED     = 42

rng = np.random.default_rng(SEED)
n   = np.arange(n_steps)

# ground truth (never available to me)
xn = x0_true + v_true * dt * n

# noisy position sensor
zn = xn + rng.normal(0, sigma_x, size=n_steps)

# velocity measured once at the start
v_measured = v_true + rng.normal(0, sigma_v)
x_dr = x0_true + v_measured * dt * n

# variances
var_meas = np.full(n_steps, sigma_x**2)
var_dr   = sigma_x**2 + n**2 * dt**2 * sigma_v**2
var_est  = (var_meas * var_dr) / (var_meas + var_dr)

# balancing factor
alpha     = var_meas / (var_meas + var_dr)
xbalanced = alpha * x_dr + (1 - alpha) * zn

# errors
err_dr   = x_dr - xn
err_meas = zn - xn
err_est  = xbalanced - xn


def save_all_figures(outdir="figures"):
    plt.style.use("seaborn-v0_8-whitegrid")

    # positions
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(n, xn, color="black", lw=1.5, label="True $x_n$")
    ax.plot(n, x_dr, color="#d62728", lw=1.2, ls="--", label="Dead reckoning $\\hat{x}_{DR}$")
    ax.plot(n, xbalanced, color="#2ca02c", lw=1.5, label="Estimate $\\hat{x}$")
    ax.scatter(n, zn, color="#1f77b4", s=8, alpha=0.5, label="Measurements $z_n$", zorder=3)
    ax.set_xlabel("Step $n$")
    ax.set_ylabel("Position")
    ax.set_title("Position over time")
    ax.legend(fontsize=8, ncol=2, framealpha=0.9)
    fig.tight_layout()
    fig.savefig(f"{outdir}/fig1_position.pdf")
    fig.savefig(f"{outdir}/fig1_position.png", dpi=150)
    plt.close(fig)

    # residuals
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.axhline(0, color="black", lw=0.8, ls=":")
    ax.fill_between(n, -2*np.sqrt(var_dr), 2*np.sqrt(var_dr), color="#d62728", alpha=0.10, label="DR $2\\sigma$")
    ax.fill_between(n, -2*np.sqrt(var_est), 2*np.sqrt(var_est), color="#2ca02c", alpha=0.15, label="Estimate $2\\sigma$")
    ax.plot(n, err_dr, color="#d62728", lw=1.2, ls="--", label="DR error")
    ax.scatter(n, err_meas, color="#1f77b4", s=8, alpha=0.45, label="Measurement error")
    ax.plot(n, err_est, color="#2ca02c", lw=1.5, label="Estimate error")
    ax.set_xlabel("Step $n$")
    ax.set_ylabel("Error")
    ax.set_title("Residuals with $2\\sigma$ confidence bands")
    ax.legend(fontsize=8, ncol=2, framealpha=0.9)
    fig.tight_layout()
    fig.savefig(f"{outdir}/fig2_residuals.pdf")
    fig.savefig(f"{outdir}/fig2_residuals.png", dpi=150)
    plt.close(fig)

    # variance
    fig, ax = plt.subplots(figsize=(6.5, 4.5))
    ax.plot(n, var_dr, color="#d62728", lw=1.4, ls="--", label="$\\mathrm{Var}(x_{DR})$")
    ax.plot(n, var_meas, color="#1f77b4", lw=1.2, ls=":", label="$\\mathrm{Var}(z_n)$")
    ax.plot(n, var_est, color="#2ca02c", lw=1.5, label="$\\mathrm{Var}(\\hat{x})$")
    ax.set_xlabel("Step $n$")
    ax.set_ylabel("Variance")
    ax.set_title("Variance growth")
    ax.legend(fontsize=8, framealpha=0.9)
    fig.tight_layout()
    fig.savefig(f"{outdir}/fig3_variance.pdf")
    fig.savefig(f"{outdir}/fig3_variance.png", dpi=150)
    plt.close(fig)

    # alpha
    fig, ax = plt.subplots(figsize=(6.5, 4.5))
    ax.plot(n, alpha, color="#ff7f0e", lw=1.5, label="$\\alpha$ (DR weight)")
    ax.plot(n, 1 - alpha, color="#1f77b4", lw=1.2, ls="--", label="$1-\\alpha$ (meas. weight)")
    ax.axhline(0.5, color="black", lw=0.6, ls=":")
    ax.set_xlabel("Step $n$")
    ax.set_ylabel("Weight")
    ax.set_ylim(-0.05, 1.05)
    ax.set_title("Optimal weights")
    ax.legend(fontsize=8, framealpha=0.9)
    fig.tight_layout()
    fig.savefig(f"{outdir}/fig4_alpha.pdf")
    fig.savefig(f"{outdir}/fig4_alpha.png", dpi=150)
    plt.close(fig)
