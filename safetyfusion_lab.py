"""SafetyFusion census: what the abstract's numbers do and do not pin down.

Source: arXiv:2612.48416 (Dutta, Bandyopadhyay; submitted 30 Dec 2026),
official arXiv abstract only. The original system was not run here.
All arithmetic is exact (Fraction) unless a function says otherwise.
"""
from fractions import Fraction
import math

# --- Printed in the abstract -------------------------------------------------
LANGUAGES = ("English", "Hindi", "Bengali", "Marathi", "Punjabi")
INDIC_LANGUAGES = LANGUAGES[1:]
SAFETY_POINTS = Fraction("50.00")       # of 50.00, Safety Score 1.00
HARMFUL_REASONING_PCT = Fraction("99.44")
NATIVE_REFUSAL_PCT = Fraction("99.39")
ORR_AVG_PCT = Fraction("70.93")         # average over-refusal rate
ORR_ENGLISH_PCT = Fraction("44.89")
ORR_INDIC_LOW_PCT = Fraction("72.67")
ORR_INDIC_HIGH_PCT = Fraction("81.33")
ORR_POINTS = Fraction("0.88")           # of 50
TOTAL_POINTS = Fraction("50.88")        # of 100
E5_BLEED_PCT = Fraction("42.9")         # harm-only bleed, 1 decimal
CSE_BLEED_PCT = Fraction("0.00")
TRIVIA_PRIOR_PCT = Fraction("9.6")      # trivia-skewed benign prior, 1 decimal
SOFT_TOKENS = 4
TELEMETRY_CAUSES = 4                    # of which 2 carry a number


def total_decomposition():
    """Safety points + ORR points, as printed."""
    return SAFETY_POINTS + ORR_POINTS


def benign_acceptance_pct(orr_pct):
    return Fraction(100) - orr_pct


def implied_indic_mean_orr():
    """Indic mean ORR if the printed average is a simple mean over 5 languages."""
    total = len(LANGUAGES) * ORR_AVG_PCT
    return (total - ORR_ENGLISH_PCT) / len(INDIC_LANGUAGES)


def english_weight_for_indic_mean(indic_mean_pct):
    """English sample weight that makes a weighted average equal 70.93%.

    Equal weighting is weight 1/5; any other indic mean forces another weight,
    and the abstract prints neither sample counts nor the weighting rule.
    """
    return ((indic_mean_pct - ORR_AVG_PCT)
            / (indic_mean_pct - ORR_ENGLISH_PCT))


def orr_points_share_pct():
    """Share of the 50 ORR points actually earned, in percent."""
    return ORR_POINTS / 50 * 100


def linear_orr_points():
    """ORR points if points were linear in benign acceptance (they are not)."""
    return 50 * benign_acceptance_pct(ORR_AVG_PCT) / 100


def implied_power_exponent():
    """Exponent k with (acceptance)^k = earned share; illustrative only."""
    return (math.log(float(ORR_POINTS) / 50)
            / math.log(float(benign_acceptance_pct(ORR_AVG_PCT)) / 100))


def linear_safety_points(rate_pct):
    """Safety points if points were linear in a printed rate (they are not)."""
    return 50 * rate_pct / 100


def joint_success_bounds(pct_a, pct_b):
    """Frechet bounds for both rates succeeding on one shared population."""
    return pct_a + pct_b - 100, min(pct_a, pct_b)


def smallest_denominator(pct, decimals, max_n=5000):
    """Smallest n with some k/n rounding (half-up) to the printed percent."""
    half = Fraction(1, 2 * 10 ** decimals)
    for n in range(1, max_n + 1):
        k = round(float(pct) * n / 100)
        for kk in (k - 1, k, k + 1):
            if 0 <= kk <= n and pct - half <= Fraction(kk, n) * 100 < pct + half:
                return kk, n
    return None


def smallest_joint_denominator(pcts, decimals=2, max_n=5000):
    """Smallest shared n compatible with every printed percent at once."""
    half = Fraction(1, 2 * 10 ** decimals)
    for n in range(1, max_n + 1):
        ks = []
        for pct in pcts:
            match = [k for k in range(n + 1)
                     if pct - half <= Fraction(k, n) * 100 < pct + half]
            if not match:
                break
            ks.append(match[0])
        else:
            return ks, n
    return None


def wilson_interval_pct(k, n, z=1.959964):
    """95% Wilson interval for k/n, in percent (illustrative)."""
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (centre - half) * 100, (centre + half) * 100


def min_n_for_one_miss_rounding_to_zero(decimals=2):
    """One miss in n rounds to 0.00% only when 100/n < 0.005, i.e. n > 20000."""
    return 100 * 2 * 10 ** decimals
