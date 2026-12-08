"""Reference and consistency checks for scalar European option pricing."""

import unittest
from itertools import product

import numpy as np

from option_sim.pricing import call_delta, call_price, put_delta, put_price, call_payoff, put_payoff


class CallPricingTests(unittest.TestCase):
    def test_reference_price(self):
        actual = call_price(100.0, 100.0, 1.0, 0.0, 0.20)
        self.assertAlmostEqual(actual, 7.965567455405804, delta=1e-8)

    def test_reference_delta(self):
        actual = call_delta(100.0, 100.0, 1.0, 0.0, 0.20)
        self.assertAlmostEqual(actual, 0.539827837277029, delta=1e-8)

    def test_positive_rate_reference(self):
        # Standard S=K=100, T=1, r=5%, sigma=20% Black-Scholes example.
        actual_price = call_price(100.0, 100.0, 1.0, 0.05, 0.20)
        actual_delta = call_delta(100.0, 100.0, 1.0, 0.05, 0.20)
        self.assertAlmostEqual(actual_price, 10.450583572185565, delta=1e-8)
        self.assertAlmostEqual(actual_delta, 0.6368306511756191, delta=1e-8)

    def test_delta_matches_central_finite_difference(self):
        h = 1e-3
        for spot in (80.0, 100.0, 120.0):
            with self.subTest(spot=spot):
                price_up = call_price(spot + h, 100.0, 0.7, 0.03, 0.25)
                price_down = call_price(spot - h, 100.0, 0.7, 0.03, 0.25)
                numerical_delta = (price_up - price_down) / (2.0 * h)
                analytic_delta = call_delta(spot, 100.0, 0.7, 0.03, 0.25)
                self.assertAlmostEqual(analytic_delta, numerical_delta, delta=1e-7)


class PutPricingTests(unittest.TestCase):
    def test_zero_rate_reference(self):
        actual = put_price(100.0, 100.0, 1.0, 0.0, 0.20)
        self.assertAlmostEqual(actual, 7.965567455405804, delta=1e-8)

    def test_positive_rate_reference(self):
        actual = put_price(100.0, 100.0, 1.0, 0.05, 0.20)
        self.assertAlmostEqual(actual, 5.573526022256971, delta=1e-8)

    def test_put_call_parity(self):
        # Independent price formulas must agree with the no-dividend identity.
        cases = product(
            (80.0, 100.0, 120.0),
            (90.0, 110.0),
            (0.1, 1.0, 2.0),
            (-0.02, 0.0, 0.05),
            (0.10, 0.40),
        )
        for spot, strike, maturity, rate, volatility in cases:
            with self.subTest(
                spot=spot, strike=strike, maturity=maturity,
                rate=rate, volatility=volatility,
            ):
                call = call_price(spot, strike, maturity, rate, volatility)
                put = put_price(spot, strike, maturity, rate, volatility)
                expected = spot - strike * np.exp(-rate * maturity)
                self.assertAlmostEqual(call - put, expected, delta=1e-10)


class PutDeltaTests(unittest.TestCase):
    def test_reference_delta(self):
        actual = put_delta(100.0, 100.0, 1.0, 0.0, 0.20)
        self.assertAlmostEqual(actual, -0.460172162722971, delta=1e-8)

    def test_positive_rate_reference_delta(self):
        actual = put_delta(100.0, 100.0, 1.0, 0.05, 0.20)
        self.assertAlmostEqual(actual, -0.3631693488243809, delta=1e-8)

    def test_delta_matches_central_finite_difference(self):
        h = 1e-3
        for spot, rate in product((80.0, 100.0, 120.0), (-0.02, 0.0, 0.05)):
            with self.subTest(spot=spot, rate=rate):
                price_up = put_price(spot + h, 100.0, 0.7, rate, 0.25)
                price_down = put_price(spot - h, 100.0, 0.7, rate, 0.25)
                numerical_delta = (price_up - price_down) / (2.0 * h)
                analytic_delta = put_delta(spot, 100.0, 0.7, rate, 0.25)
                self.assertAlmostEqual(analytic_delta, numerical_delta, delta=1e-7)



class InputValidationTests(unittest.TestCase):
    def test_option_rejects_negative_spots(self):
        with self.assertRaises(ValueError):
            call_price(-100, 100, 1, 0.05, 0.20)
        with self.assertRaises(ValueError):    
            put_price(-100, 100, 1, 0.05, 0.20)

    def test_option_rejects_zero_vol(self):
        with self.assertRaises(ValueError):
            call_price(100, 100, 1, 0.05, 0)
        with self.assertRaises(ValueError):
            put_price(100, 100, 1, 0.05, 0)

    def test_rate_nan(self):
        with self.assertRaises(ValueError):
            call_price(100, 100, 1, float("nan"), 0.20)
        with self.assertRaises(ValueError):
            put_price(100, 100, 1, float("nan"), 0.20)


class PayoffTests(unittest.TestCase):
    def test_payoff(self):
        self.assertEqual(call_payoff(120,100),20)
        self.assertEqual(call_payoff(80, 100), 0)
        self.assertEqual(call_payoff(100, 100), 0)
        self.assertEqual(put_payoff(120,100),0)
        self.assertEqual(put_payoff(80, 100), 20)
        self.assertEqual(put_payoff(100, 100), 0)


if __name__ == '__main__':
    unittest.main()
