# scikit-learn

Machine-learning library. The team used it in two launch/fresh-token screens: logistic regression, scaling, and AUC-style scores.

- **Version checked:** 1.9.1 (PyPI current on 2026-12-06; not installed in the box system Python). Docs: [scikit-learn 1.9.1](https://scikit-learn.org/stable/). Repo: https://github.com/scikit-learn/scikit-learn.
- **Install:** `pip install -U scikit-learn` or `conda install -c conda-forge scikit-learn` (README).

**Calls the team actually uses:**

- `sklearn.linear_model.LogisticRegression(penalty='deprecated', *, C=1.0, l1_ratio=0.0, dual=False, tol=0.0001, fit_intercept=True, intercept_scaling=1, class_weight=None, random_state=None, solver='lbfgs', max_iter=100, verbose=0, warm_start=False, n_jobs=None)` — from the 1.9.1 docs. Regularization is applied by default. `penalty` was deprecated in 1.8 and will be removed in 1.10; use `l1_ratio` and `C` (`C=np.inf` for no penalty). Then `.fit(X, y)` / `.predict_proba(X)` — confirm those method pages before coding.
- `sklearn.preprocessing.StandardScaler` and `sklearn.metrics.roc_auc_score` / `average_precision_score` are also imported in team scripts. Exact constructor signatures were not copied here; read the current 1.9.1 pages before use: [StandardScaler](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html), [roc_auc_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.roc_auc_score.html), [average_precision_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html).

**Gotchas:** Default logistic regression is regularized (`C=1.0`). `max_iter=100` can fail to converge. Solver and penalty combinations are restricted (see the 1.9.1 page). Scores from these screens are research only, not live trading signals.

**Don't guess** 1.8+ penalty/`l1_ratio` changes or metric arguments — open the 1.9.1 page.
