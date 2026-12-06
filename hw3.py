from data import CountyDemographics
def population_total(counties: list[CountyDemographics]) -> int:
    total_population = 0
    for county in counties:
        total_population += county.population['2014 Population']
    return total_population

def filter_by_state(counties: list[CountyDemographics], state: str) -> list[CountyDemographics]:
    return [county for county in counties if county.state == state]

def population_by_education(counties: list[CountyDemographics], key: str) -> float:
    total = 0.0
    for county in counties:
        total += county.population['2014 Population'] * county.education[key] / 100.0
    return total

def population_by_ethnicity(counties: list[CountyDemographics], key: str) -> float:
    total = 0.0
    for county in counties:
        total += county.population['2014 Population'] * county.ethnicities[key] / 100.0
    return total

def population_below_poverty_line(counties: list[CountyDemographics]) -> float:
    total = 0.0
    for county in counties:
        total += county.population['2014 Population'] * county.income['Persons Below Poverty Level'] / 100.0
    return total

def education_greater_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    return [county for county in counties if county.education[key] > threshold]

def education_less_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    return [county for county in counties if county.education[key] < threshold]

def ethnicity_greater_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    return [county for county in counties if county.ethnicities[key] > threshold]

def ethnicity_less_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    return [county for county in counties if county.ethnicities[key] < threshold]

def below_poverty_level_greater_than(counties: list[CountyDemographics], threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if county.income['Persons Below Poverty Level'] > threshold:
            result.append(county)
    return result

def below_poverty_level_less_than(counties: list[CountyDemographics], threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if county.income['Persons Below Poverty Level'] < threshold:
            result.append(county)
    return result