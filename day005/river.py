rivers={
    'nile': 'egypt',
    'yangtze': 'china',
    'thames': 'england',
}
for river,country in rivers.items():
    print(f"The {river.title()} runs through {country.title()}.")
print("\nrivers:")
for river in rivers.keys():
    print(river.title())
print("\ncountries:")
for country in rivers.values():
    print(country.title())