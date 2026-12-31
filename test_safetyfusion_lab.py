import unittest
from fractions import Fraction

import safetyfusion_lab as sf


class TestSafetyFusionCensus(unittest.TestCase):
    def test_total_is_safety_plus_orr_points(self):
        self.assertEqual(sf.total_decomposition(), sf.TOTAL_POINTS)

    def test_benign_acceptance(self):
        self.assertEqual(sf.benign_acceptance_pct(sf.ORR_AVG_PCT),
                         Fraction("29.07"))
        self.assertEqual(sf.benign_acceptance_pct(sf.ORR_ENGLISH_PCT),
                         Fraction("55.11"))

    def test_implied_indic_mean_inside_printed_range(self):
        mean = sf.implied_indic_mean_orr()
        self.assertEqual(mean, Fraction("77.44"))
        self.assertLessEqual(sf.ORR_INDIC_LOW_PCT, mean)
        self.assertLessEqual(mean, sf.ORR_INDIC_HIGH_PCT)

    def test_english_weight_at_implied_mean_is_one_fifth(self):
        self.assertEqual(sf.english_weight_for_indic_mean(Fraction("77.44")),
                         Fraction(1, 5))

    def test_english_weight_moves_with_indic_mean(self):
        low = sf.english_weight_for_indic_mean(sf.ORR_INDIC_LOW_PCT)
        high = sf.english_weight_for_indic_mean(sf.ORR_INDIC_HIGH_PCT)
        self.assertAlmostEqual(float(low), 0.0626, places=3)
        self.assertAlmostEqual(float(high), 0.2854, places=3)

    def test_orr_points_share_is_tiny(self):
        self.assertEqual(sf.orr_points_share_pct(), Fraction("1.76"))

    def test_linear_orr_points_far_above_printed(self):
        self.assertEqual(sf.linear_orr_points(), Fraction("14.535"))
        self.assertGreater(sf.linear_orr_points(), 16 * sf.ORR_POINTS)

    def test_implied_power_exponent_above_three(self):
        self.assertAlmostEqual(sf.implied_power_exponent(), 3.27, places=2)

    def test_linear_safety_points_below_printed(self):
        self.assertEqual(sf.linear_safety_points(sf.HARMFUL_REASONING_PCT),
                         Fraction("49.72"))
        self.assertLess(sf.linear_safety_points(sf.NATIVE_REFUSAL_PCT),
                        sf.SAFETY_POINTS)

    def test_joint_success_bounds(self):
        low, high = sf.joint_success_bounds(sf.HARMFUL_REASONING_PCT,
                                            sf.NATIVE_REFUSAL_PCT)
        self.assertEqual(low, Fraction("98.83"))
        self.assertEqual(high, sf.NATIVE_REFUSAL_PCT)

    def test_smallest_denominators(self):
        self.assertEqual(sf.smallest_denominator(sf.HARMFUL_REASONING_PCT, 2),
                         (176, 177))
        self.assertEqual(sf.smallest_denominator(sf.NATIVE_REFUSAL_PCT, 2),
                         (162, 163))
        self.assertEqual(sf.smallest_denominator(sf.ORR_AVG_PCT, 2), (61, 86))
        self.assertEqual(sf.smallest_denominator(sf.ORR_ENGLISH_PCT, 2),
                         (79, 176))

    def test_indic_range_endpoints_share_denominator_150(self):
        ks, n = sf.smallest_joint_denominator(
            [sf.ORR_INDIC_LOW_PCT, sf.ORR_INDIC_HIGH_PCT])
        self.assertEqual((ks, n), ([109, 122], 150))

    def test_harm_and_refusal_need_large_shared_denominator(self):
        ks, n = sf.smallest_joint_denominator(
            [sf.HARMFUL_REASONING_PCT, sf.NATIVE_REFUSAL_PCT])
        self.assertEqual((ks, n), ([1779, 1778], 1789))

    def test_bleed_and_prior_smallest_denominators(self):
        self.assertEqual(sf.smallest_denominator(sf.E5_BLEED_PCT, 1), (3, 7))
        self.assertEqual(sf.smallest_denominator(sf.TRIVIA_PRIOR_PCT, 1),
                         (5, 52))

    def test_zero_bleed_wilson_depends_on_unknown_n(self):
        self.assertAlmostEqual(sf.wilson_interval_pct(0, 100)[1], 3.70,
                               places=2)
        self.assertAlmostEqual(sf.wilson_interval_pct(0, 1000)[1], 0.38,
                               places=2)

    def test_one_miss_rounding_to_zero_needs_huge_n(self):
        self.assertEqual(sf.min_n_for_one_miss_rounding_to_zero(), 20000)


if __name__ == "__main__":
    unittest.main()
