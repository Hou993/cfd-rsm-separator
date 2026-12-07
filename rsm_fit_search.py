"""Response-surface fitting and constrained search for the ten simulated cases.

Reproduces the numbers reported in the paper:
  R2 = 0.970, adjusted R2 = 0.933, LOOCV Q2 = 0.711, RMSE = 6.44 %
  optimum: 0.20 m3/h, 80.2 C, eta = 74.77 %

Usage
-----
    python rsm_fit_search.py
"""

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

DATA = "cases.csv"          # columns: T (deg C), Q (m3/h), eta (%)
FORMULA = "eta ~ T + Q + T:Q + I(T**2) + I(Q**2)"


def load_cases(path=DATA):
    """Read the ten cases listed in Table 3 of the paper."""
    return pd.read_csv(path)


def fit_model(df):
    """Ordinary least squares fit of the quadratic response surface."""
    return smf.ols(FORMULA, df).fit()


def loocv(model_factory, df):
    """Leave-one-out cross-validation: returns Q2 and RMSE."""
    y = df["eta"].to_numpy()
    pred = np.empty_like(y)
    for i in range(len(df)):
        train = df.drop(index=df.index[i])
        pred[i] = float(model_factory(train).predict(df.iloc[[i]]).iloc[0])
    press = np.sum((y - pred) ** 2)
    q2 = 1.0 - press / np.sum((y - y.mean()) ** 2)
    rmse = np.sqrt(press / len(y))
    return q2, rmse


def constrained_search(model, t_range=(70.0, 90.0), q_range=(0.20, 0.35),
                       t_step=0.1, q_step=0.005):
    """Evaluate the fitted surface on a grid and return its maximum."""
    t = np.arange(t_range[0], t_range[1] + 1e-9, t_step)
    q = np.arange(q_range[0], q_range[1] + 1e-9, q_step)
    T, Q = np.meshgrid(t, q)
    eta = model.predict(pd.DataFrame({"T": T.ravel(), "Q": Q.ravel()})).values
    eta = eta.reshape(T.shape)
    i = np.unravel_index(eta.argmax(), eta.shape)
    return float(T[i]), float(Q[i]), float(eta[i])


def main():
    df = load_cases()
    model = fit_model(df)

    print(f"cases           : {len(df)}")
    print(f"R2              : {model.rsquared:.4f}")
    print(f"adjusted R2     : {model.rsquared_adj:.4f}")

    q2, rmse = loocv(fit_model, df)
    print(f"LOOCV Q2        : {q2:.4f}")
    print(f"LOOCV RMSE      : {rmse:.2f} %")

    t_opt, q_opt, eta_opt = constrained_search(model)
    print(f"optimum         : T = {t_opt:.1f} C, Q = {q_opt:.3f} m3/h, eta = {eta_opt:.2f} %")

    # the baseline in the paper is the *simulated* value at (0.25 m3/h, 70 C)
    print(f"gain vs baseline 72.0 % : {eta_opt - 72.0:.2f} points")


if __name__ == "__main__":
    main()
