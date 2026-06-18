from selenium import webdriver
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
import time
import csv
import os

def scrape_usm_list(presidents_or_deans, semester, year):
    presidents_or_deans = presidents_or_deans.lower().strip()
    semester = semester.lower().strip() 
    year = str(year)
    driver = webdriver.Chrome()

    output_dir = "data"
    os.makedirs(output_dir, exist_ok=True)

    url = f"https://www.usm.edu/registrar/{presidents_or_deans}-list/{semester}-{year}.php"
    driver.get(url)

    old_source = driver.page_source

    filename = os.path.join(output_dir, f"{presidents_or_deans}_{year}_{semester}.csv")
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Last name", "First name", "City", "State"])


        while True:
            html = driver.page_source
            soup = BeautifulSoup(html, 'html.parser')

            trbody = soup.find_all("tr")

            for row in trbody:
                tds = row.find_all('td')
                if len(tds) >= 4:
                    data = (tds[0].text.strip(), tds[1].text.strip(), tds[2].text.strip(), tds[3].text.strip())
                    writer.writerow(data)

            try:
                next_btn = driver.find_element(By.CSS_SELECTOR, "button.dt-paging-button.next")

                driver.execute_script("arguments[0].click();", next_btn)
                time.sleep(1)

                new_source = driver.page_source
                if new_source == old_source:
                    break
                old_source = new_source 

            

            except:
                print("no more pages")
                break

    driver.quit()
    print(f"Data saved to {filename}")


# input your stuff here to scrape accordingly

presidents_or_deans = "presidents"
semester = 'summer'
year = "2024"

scrape_usm_list(presidents_or_deans, semester, year)