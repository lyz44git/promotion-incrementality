"""Closed-form stacked difference-in-differences with Wing-Freedman-Hollingsworth weights and a household
cluster bootstrap.

For household-stack rows i in cells c (a cell is a stack, or a stack x tercile), with a change Δ_i of the outcome
from its pre-window mean (or from week -1 for event-study coefficients) and row weights m_i (1, or a household's
bootstrap multiplicity):

    ATT = Σ_c N_c^T [ mean_{T,c} Δ − mean_{C,c} Δ ] / Σ_c N_c^T,

using only cells with treated and control rows. This equals the weighted regression of the outcome on treated x
period with household-by-stack and cell-by-period fixed effects, treated weight 1 and control weight
(N_c^T / N^T) / (N_c^C / N^C) (Wing, Freedman and Hollingsworth, 2024); `tests/test_stacked.py` checks the
equivalence numerically.
"""
import numpy as np
import scipy.sparse as sp


class Stacked:
    def __init__(self, cell, treated, household, delta, level):
        """cell, treated, household: arrays of length n. delta: (n, m) changes. level: (n, m) treated-period levels
        used for treated means (for example spend on promoted products during the campaign)."""
        self.n = len(cell)
        cells, self.cell_idx = np.unique(cell, return_inverse=True)
        self.S = sp.csr_matrix((np.ones(self.n), (self.cell_idx, np.arange(self.n))), shape=(len(cells), self.n))
        self.T = np.asarray(treated, bool)
        hh, self.hh_idx = np.unique(household, return_inverse=True)
        self.n_hh = len(hh)
        self.delta = np.asarray(delta, float)
        self.level = np.asarray(level, float)

        # group of each cell (for estimates by subgroup); default: one group
        self.cell_group = np.zeros(len(cells), int)
        self.n_groups = 1

    def set_groups(self, group):
        """group: array of length n (constant within cell). Estimates are then returned per group."""
        g = np.asarray(group)
        self.cell_group = np.zeros(self.S.shape[0], int)
        self.cell_group[self.cell_idx] = g
        self.n_groups = int(self.cell_group.max()) + 1
        return self

    def estimate(self, mult=None):
        """Returns att (G, m) and treated means of `level` (G, m)."""
        m = np.ones(self.n) if mult is None else mult
        wt, wc = m * self.T, m * (~self.T)
        nT, nC = self.S @ wt, self.S @ wc
        sT = self.S @ (self.delta * wt[:, None])
        sC = self.S @ (self.delta * wc[:, None])
        lT = self.S @ (self.level * wt[:, None])
        ok = (nT > 0) & (nC > 0)
        w = np.where(ok, nT, 0.0)
        diff = np.where(ok[:, None], sT / np.where(nT > 0, nT, 1)[:, None] - sC / np.where(nC > 0, nC, 1)[:, None], 0)
        G = sp.csr_matrix((np.ones(len(w)), (self.cell_group, np.arange(len(w)))), shape=(self.n_groups, len(w)))
        att = (G @ (w[:, None] * diff)) / (G @ w)[:, None]
        tmean = (G @ (lT * ok[:, None])) / (G @ np.where(ok, nT, 0.0))[:, None]
        return att, tmean

    def bootstrap(self, B, seed):
        rng = np.random.default_rng(seed)
        atts, tmeans = [], []
        for _ in range(B):
            cnt = np.bincount(rng.integers(0, self.n_hh, self.n_hh), minlength=self.n_hh).astype(float)
            a, t = self.estimate(cnt[self.hh_idx])
            atts.append(a)
            tmeans.append(t)
        return np.array(atts), np.array(tmeans)


def ci(x, axis=0):
    return np.percentile(x, [2.5, 97.5], axis=axis)
