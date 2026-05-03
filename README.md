# USM Deans and Presidents Lists

This project scrapes University of Southern Mississippi and then adds country data for each city, it then allows to visualize the students in these lists on a map

## What it does 

- `scraper.py` scrapes the student data from the usm website and stores it in csv's
- `transform.py` adds a `Country` column by matching U.S. states to `USA` and looking up city names in `worldcities.csv` for international students.
- `ubicate.py` reads the transformed CSV and builds a visual map with Plotly.

## Files

- `scraper.py` - scrape a deans or presidents list into CSV
- `transform.py` - add country information to the CSV
- `ubicate.py` - create a world map visualization
- `worldcities.csv` - city-to-country lookup data
- `*.csv` - saved output files from scraping and transforming

## Requirements

Install the Python packages listed in `requirements.txt`:

```bash
pip install -r requirements.txt
```

You also need Google Chrome installed for Selenium to work with `scraper.py`.

## Usage

### 1. Scrape a list

Edit the values at the bottom of `scraper.py`:

```
python
presidents_or_deans = "deans"
semester = "spring"
year = "2024"
```
/!\ note the accepted values span from fall 2024 through fall 2025 due to the website's formatting constraints /!\

Then run:


python scraper.py
```

This creates a file like `deans_2024_spring.csv`.

### 2. Add country data

Edit the values at the bottom of `transform.py` to match the CSV you want to transform, then run:

```bash
python transform.py
```

This creates a file like `deans_2024_spring_+_country.csv`.

### 3. Build the map

Edit `ubicate.py` so it reads the transformed CSV you want to visualize, then run:

```bash
python ubicate.py
```

## Notes

- `transform.py` expects `worldcities.csv` to be present in the same folder.
- The scraper uses the USM registrar website and may need updates if the site layout changes.

## License

Released under the MIT License. See `LICENSE` for details.
