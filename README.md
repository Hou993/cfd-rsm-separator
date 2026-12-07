# CFD–RSM optimisation of a horizontal gas–liquid separator

Reproduction material for the paper *Numerical Study and Process Optimization of a
Horizontal Gas–Liquid Separator for Alkaline Water Electrolysis Based on CFD and RSM*.

The repository contains the ten CFD cases reported in Table 3 of the paper (separation
efficiency at the liquid outlet) and the Python script that

1. fits the quadratic response-surface model,
2. computes the leave-one-out cross-validation statistics, and
3. evaluates the fitted surface on a grid over the pump-limited operating window to
   locate the optimum.

The CFD itself (Euler–Euler two-fluid model, ANSYS Fluent 2020 R2) is not distributed
here; only the post-processing of the simulated efficiencies is.

## Files

| File | Content |
|---|---|
| `cases.csv` | Ten cases: temperature (°C), circulation flow rate (m³/h), separation efficiency (%) |
| `rsm_fit_search.py` | Model fitting, LOOCV, grid search |
| `requirements.txt` | Python dependencies |

## Requirements

Python 3.9 or later, with

```
pip install -r requirements.txt
```

## Usage

```
python rsm_fit_search.py
```

Expected output

```
cases           : 10
R2              : 0.9702
adjusted R2     : 0.9329
LOOCV Q2        : 0.7113
LOOCV RMSE      : 6.44 %
optimum         : T = 80.2 C, Q = 0.200 m3/h, eta = 74.77 %
gain vs baseline 72.0 % : 2.77 points
```

## Model

The response surface is quadratic in temperature `T` and flow rate `Q`:

```
eta = b0 + b1*T + b2*Q + b12*T*Q + b11*T^2 + b22*Q^2
```

The coefficients are estimated by ordinary least squares (`statsmodels`), and the
constrained search is performed on a grid of 0.1 °C × 0.005 m³/h inside the
pump-limited window 0.20–0.35 m³/h and 70–90 °C.

## Licence

MIT.
