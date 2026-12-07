import unittest

from data import CountyDemographics

from hw4 import (
    get_field_category,
    strip_prefix,
    parse_operation,
    apply_filter_gt,
    apply_filter_lt,
    population_for_field
)


class TestHW4(unittest.TestCase):

    def setUp(self):

        self.county1 = CountyDemographics(
            {},
            "A",
            {
                "Bachelor's Degree or Higher": 50.0,
                "High School or Higher": 90.0
            },
            {
                "Asian Alone": 45.0,
                "White Alone": 40.0
            },
            {
                "Persons Below Poverty Level": 10.0
            },
            {
                "2014 Population": 1000
            },
            "CA"
        )

        self.county2 = CountyDemographics(
            {},
            "B",
            {
                "Bachelor's Degree or Higher": 20.0,
                "High School or Higher": 70.0
            },
            {
                "Asian Alone": 10.0,
                "White Alone": 80.0
            },
            {
                "Persons Below Poverty Level": 20.0
            },
            {
                "2014 Population": 2000
            },
            "NV"
        )

        self.counties = [
            self.county1,
            self.county2
        ]

    # -------------------------
    # get_field_category
    # -------------------------

    def test_category_education(self):
        self.assertEqual(
            get_field_category(
                "Education.High School or Higher"
            ),
            "education"
        )

    def test_category_ethnicity(self):
        self.assertEqual(
            get_field_category(
                "Ethnicities.Asian Alone"
            ),
            "ethnicity"
        )

    # -------------------------
    # strip_prefix
    # -------------------------

    def test_strip_education(self):
        self.assertEqual(
            strip_prefix(
                "Education.High School or Higher"
            ),
            "High School or Higher"
        )

    def test_strip_ethnicity(self):
        self.assertEqual(
            strip_prefix(
                "Ethnicities.Asian Alone"
            ),
            "Asian Alone"
        )

    # -------------------------
    # parse_operation
    # -------------------------

    def test_parse_display(self):
        self.assertEqual(
            parse_operation("display"),
            ("display",)
        )

    def test_parse_filter_state(self):
        self.assertEqual(
            parse_operation(
                "filter-state:CA"
            ),
            ("filter-state", "CA")
        )

    def test_parse_filter_gt(self):
        self.assertEqual(
            parse_operation(
                "filter-gt:Education.High School or Higher:80"
            ),
            (
                "filter-gt",
                "Education.High School or Higher",
                80.0
            )
        )

    def test_parse_invalid_number(self):
        with self.assertRaises(ValueError):
            parse_operation(
                "filter-gt:Education.High School or Higher:hello"
            )

    def test_parse_invalid_field(self):
        with self.assertRaises(ValueError):
            parse_operation(
                "percent:NotARealField"
            )

    # -------------------------
    # apply_filter_gt
    # -------------------------

    def test_filter_gt_education(self):

        result = apply_filter_gt(
            self.counties,
            "Education.Bachelor's Degree or Higher",
            40
        )

        self.assertEqual(
            result,
            [self.county1]
        )

    def test_filter_gt_ethnicity(self):

        result = apply_filter_gt(
            self.counties,
            "Ethnicities.Asian Alone",
            20
        )

        self.assertEqual(
            result,
            [self.county1]
        )

    # -------------------------
    # apply_filter_lt
    # -------------------------

    def test_filter_lt_education(self):

        result = apply_filter_lt(
            self.counties,
            "Education.High School or Higher",
            80
        )

        self.assertEqual(
            result,
            [self.county2]
        )

    def test_filter_lt_poverty(self):

        result = apply_filter_lt(
            self.counties,
            "Income.Persons Below Poverty Level",
            15
        )

        self.assertEqual(
            result,
            [self.county1]
        )

    # -------------------------
    # population_for_field
    # -------------------------

    def test_population_education(self):

        result = population_for_field(
            self.counties,
            "Education.Bachelor's Degree or Higher"
        )

        self.assertAlmostEqual(
            result,
            900.0
        )

    def test_population_poverty(self):

        result = population_for_field(
            self.counties,
            "Income.Persons Below Poverty Level"
        )

        self.assertAlmostEqual(
            result,
            500.0
        )


if __name__ == "__main__":
    unittest.main()