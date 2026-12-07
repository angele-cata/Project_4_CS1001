import sys
import build_data

from hw3 import (
    population_total,
    filter_by_state,
    population_by_education,
    population_by_ethnicity,
    population_below_poverty_line,
    education_greater_than,
    education_less_than,
    ethnicity_greater_than,
    ethnicity_less_than,
    below_poverty_level_greater_than,
    below_poverty_level_less_than
)

SUPPORTED_FIELDS = {
    "Education.Bachelor's Degree or Higher",
    "Education.High School or Higher",
    "Ethnicities.American Indian and Alaska Native Alone",
    "Ethnicities.Asian Alone",
    "Ethnicities.Black Alone",
    "Ethnicities.Hispanic or Latino",
    "Ethnicities.Native Hawaiian and Other Pacific Islander Alone",
    "Ethnicities.Two or More Races",
    "Ethnicities.White Alone",
    "Ethnicities.White Alone, not Hispanic or Latino",
    "Income.Persons Below Poverty Level"
}


def get_field_category(field: str) -> str:
    if field.startswith("Education."):
        return "education"

    if field.startswith("Ethnicities."):
        return "ethnicity"

    return "income"


def strip_prefix(field: str) -> str:
    if "." not in field:
        return field

    return field.split(".", 1)[1]


def parse_operation(line: str) -> tuple:
    parts = [part.strip() for part in line.split(":")]

    operation = parts[0]

    if operation == "display":
        return ("display",)

    if operation == "population-total":
        return ("population-total",)

    if operation == "filter-state":

        if len(parts) != 2 or parts[1] == "":
            raise ValueError("invalid state filter")

        return ("filter-state", parts[1])

    if operation == "population":

        if len(parts) != 2:
            raise ValueError("invalid population operation")

        if parts[1] not in SUPPORTED_FIELDS:
            raise ValueError("unsupported field")

        return ("population", parts[1])

    if operation == "percent":

        if len(parts) != 2:
            raise ValueError("invalid percent operation")

        if parts[1] not in SUPPORTED_FIELDS:
            raise ValueError("unsupported field")

        return ("percent", parts[1])

    if operation in ("filter-gt", "filter-lt"):

        if len(parts) != 3:
            raise ValueError("incorrect argument count")

        if parts[1] not in SUPPORTED_FIELDS:
            raise ValueError("unsupported field")

        try:
            threshold = float(parts[2])
        except ValueError:
            raise ValueError("invalid numeric argument")

        return (operation, parts[1], threshold)

    raise ValueError("unknown operation")


def apply_filter_gt(counties, field, threshold):
    category = get_field_category(field)
    key = strip_prefix(field)

    if category == "education":
        return education_greater_than(counties, key, threshold)

    if category == "ethnicity":
        return ethnicity_greater_than(counties, key, threshold)

    return below_poverty_level_greater_than(counties, threshold)


def apply_filter_lt(counties, field, threshold):
    category = get_field_category(field)
    key = strip_prefix(field)

    if category == "education":
        return education_less_than(counties, key, threshold)

    if category == "ethnicity":
        return ethnicity_less_than(counties, key, threshold)

    return below_poverty_level_less_than(counties, threshold)


def population_for_field(counties, field):
    category = get_field_category(field)
    key = strip_prefix(field)

    if category == "education":
        return population_by_education(counties, key)

    if category == "ethnicity":
        return population_by_ethnicity(counties, key)

    return population_below_poverty_line(counties)


def display_counties(counties):
    for county in counties:
        print(f"{county.county}, {county.state}")
        print(f"Population: {county.population}")
        print(f"Education: {county.education}")
        print(f"Ethnicities: {county.ethnicities}")
        print(f"Income: {county.income}")
        print()


def process_operation(operation, counties):

    op = operation[0]

    if op == "display":
        display_counties(counties)
        return counties

    if op == "filter-state":

        result = filter_by_state(
            counties,
            operation[1]
        )

        print(
            f"Filter: state == {operation[1]} ({len(result)} entries)"
        )

        return result

    if op == "filter-gt":

        result = apply_filter_gt(
            counties,
            operation[1],
            operation[2]
        )

        print(
            f"Filter: {operation[1]} gt {operation[2]} ({len(result)} entries)"
        )

        return result

    if op == "filter-lt":

        result = apply_filter_lt(
            counties,
            operation[1],
            operation[2]
        )

        print(
            f"Filter: {operation[1]} lt {operation[2]} ({len(result)} entries)"
        )

        return result

    if op == "population-total":

        print(
            f"2014 population: {population_total(counties)}"
        )

        return counties

    if op == "population":

        amount = population_for_field(
            counties,
            operation[1]
        )

        print(
            f"2014 {operation[1]} population: {amount}"
        )

        return counties

    if op == "percent":

        total = population_total(counties)

        if total == 0:
            print(
                "Error: percentage undefined because total population is zero"
            )
            return counties

        subpopulation = population_for_field(
            counties,
            operation[1]
        )

        percent = (
            subpopulation / total
        ) * 100

        print(
            f"2014 {operation[1]} percentage: {percent}"
        )

        return counties

    return counties


def main() -> None:

    if len(sys.argv) != 2:
        print(
            "Usage: python hw4.py <operations file>"
        )
        return

    filename = sys.argv[1]

    try:

        with open(filename, "r") as infile:

            current = build_data.get_data()

            print(
                f"Loaded {len(current)} entries"
            )

            for line_number, line in enumerate(
                infile,
                start=1
            ):

                line = line.strip()

                if line == "":
                    continue

                try:

                    operation = parse_operation(line)

                    current = process_operation(
                        operation,
                        current
                    )

                except ValueError as err:

                    print(
                        f"Line {line_number}: {err}"
                    )

    except FileNotFoundError:

        print(
            f"Error: could not open file '{filename}'"
        )


if __name__ == "__main__":
    main()