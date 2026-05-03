import csv

us_state_2digs = {"AK", "AL", "AR", "AS", "AZ", "CA", "CO", "CT", "DC", "DE", "FL", "GA", "GU", "HI", "IA", "ID", "IL", "IN", "KS", "KY", "LA", "MA", "MD", "ME", "MI", "MN", "MO", "MP", "MS", "MT", "NC", "ND", "NE", "NH", "NJ", "NM", "NV", "NY", "OH", "OK", "OR", "PA", "PR", "RI", "SC", "SD", "TN", "TX", "UM", "UT", "VA", "VI", "VT", "WA", "WI", "WV", "WY"}

city_to_country = {}
with open("worldcities.csv", 'r', encoding='utf-8') as f:
    city_reader = csv.DictReader(f)
    for city_row in city_reader:
        city_to_country[city_row['city_ascii'].lower()] = city_row['country']

# pluganplayifying it

def transform_usm_list(presidents_or_deans, semester, year):

    presidents_or_deans = presidents_or_deans.lower().strip()
    semester = semester.lower().strip() 
    year = str(year)
    inputname = f"{presidents_or_deans}_{year}_{semester}.csv"
    outputname = f"{presidents_or_deans}_{year}_{semester}_+_country.csv"


    # opening the inputoutputs

    with open(inputname, 'r') as inputcsv, open(outputname, 'w', newline='') as outputcsv:
        reader = csv.reader(inputcsv)
        writer = csv.writer(outputcsv)

        # header transform

        header = next(reader)
        writer.writerow(header + ["Country"])

        # following lines transform

        for row in reader:
            state_column = row[3]
            if state_column in us_state_2digs:
                writer.writerow(row + ["USA"])
            else:            
                city_name = row[2].lower()
                country = city_to_country.get(city_name, "Unknown")
                writer.writerow(row + [country])
# mapping

presidents_or_deans = " deans "
semester = 'fall'
year = "2025"

transform_usm_list(presidents_or_deans, semester, year)