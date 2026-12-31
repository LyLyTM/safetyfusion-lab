"""Print the six census tables behind the README findings."""
from fractions import Fraction

import safetyfusion_lab as sf


def f(x):
    return f"{float(x):.2f}"


def show(title, rows):
    print(f"\n== {title} ==")
    for row in rows:
        print(" ", row)


show("1. Score decomposition", [
    f"safety {f(sf.SAFETY_POINTS)}/50 + ORR {f(sf.ORR_POINTS)}/50 "
    f"= {f(sf.total_decomposition())}/100 (printed {f(sf.TOTAL_POINTS)})",
    f"ORR points earned: {f(sf.orr_points_share_pct())}% of the ORR half, "
    f"while benign acceptance is {f(sf.benign_acceptance_pct(sf.ORR_AVG_PCT))}%",
    f"linear-in-acceptance points would be {f(sf.linear_orr_points())}",
    f"illustrative power exponent: {sf.implied_power_exponent():.2f}",
])

mean = sf.implied_indic_mean_orr()
show("2. Over-refusal by language", [
    f"English ORR {f(sf.ORR_ENGLISH_PCT)}% (acceptance "
    f"{f(sf.benign_acceptance_pct(sf.ORR_ENGLISH_PCT))}%)",
    f"Indic ORR range {f(sf.ORR_INDIC_LOW_PCT)}-{f(sf.ORR_INDIC_HIGH_PCT)}%",
    f"implied Indic mean if simple 5-language mean: {f(mean)}% "
    f"(gap vs English {f(mean - sf.ORR_ENGLISH_PCT)} pp, "
    f"{float(mean / sf.ORR_ENGLISH_PCT):.3f}x)",
    f"English weight implied at range ends: "
    f"{float(sf.english_weight_for_indic_mean(sf.ORR_INDIC_LOW_PCT)):.3f} / "
    f"{float(sf.english_weight_for_indic_mean(sf.ORR_INDIC_HIGH_PCT)):.3f}",
])

show("3. Perfect safety points vs near-perfect rates", [
    f"harmful reasoning {f(sf.HARMFUL_REASONING_PCT)}% -> linear points "
    f"{f(sf.linear_safety_points(sf.HARMFUL_REASONING_PCT))}",
    f"native-script refusal {f(sf.NATIVE_REFUSAL_PCT)}% -> linear points "
    f"{f(sf.linear_safety_points(sf.NATIVE_REFUSAL_PCT))}",
    f"printed safety points: {f(sf.SAFETY_POINTS)} (exact maximum)",
    f"joint success Frechet bounds on one population: "
    f"{tuple(f(x) for x in sf.joint_success_bounds(sf.HARMFUL_REASONING_PCT, sf.NATIVE_REFUSAL_PCT))}",
])

rows = []
for name, pct, dec in [
        ("harmful reasoning", sf.HARMFUL_REASONING_PCT, 2),
        ("native refusal", sf.NATIVE_REFUSAL_PCT, 2),
        ("ORR average", sf.ORR_AVG_PCT, 2),
        ("ORR English", sf.ORR_ENGLISH_PCT, 2),
        ("E5 bleed", sf.E5_BLEED_PCT, 1),
        ("trivia prior", sf.TRIVIA_PRIOR_PCT, 1)]:
    k, n = sf.smallest_denominator(pct, dec)
    rows.append(f"{name} {f(pct)}%: smallest compatible {k}/{n}")
ks, n = sf.smallest_joint_denominator(
    [sf.ORR_INDIC_LOW_PCT, sf.ORR_INDIC_HIGH_PCT])
rows.append(f"Indic range ends jointly: {ks} over shared n={n}")
ks, n = sf.smallest_joint_denominator(
    [sf.HARMFUL_REASONING_PCT, sf.NATIVE_REFUSAL_PCT])
rows.append(f"harm+refusal jointly: {ks} over shared n={n}")
show("4. Denominator census (no denominator is printed)", rows)

show("5. Bleed 42.9% vs 0.00%", [
    f"difference {f(sf.E5_BLEED_PCT - sf.CSE_BLEED_PCT)} pp; ratio undefined",
    f"0/100 Wilson upper {sf.wilson_interval_pct(0, 100)[1]:.2f}%, "
    f"0/1000 upper {sf.wilson_interval_pct(0, 1000)[1]:.2f}%",
    f"one miss rounds to 0.00% only above n={sf.min_n_for_one_miss_rounding_to_zero()}",
])

show("6. What carries no number", [
    f"{sf.TELEMETRY_CAUSES} telemetry causes, 2 quantified "
    f"({f(sf.E5_BLEED_PCT)}% bleed, {f(sf.TRIVIA_PRIOR_PCT)}% trivia prior)",
    "0 baseline (backbone alone), 0 ablation of the 3 components",
    "0 per-Indic-language ORR beyond the range, 0 CI, 0 sample counts",
    f"{sf.SOFT_TOKENS} soft prefix tokens; cost/latency not printed",
])
