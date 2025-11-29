from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

# Initialize WebDriver
chrome_setup = ChromeDriverManager().install()
browser = webdriver.Chrome(service=Service(chrome_setup))

browser.get("https://www.imdb.com/chart/top/")
time.sleep(5)  # Allow dynamic content to load

movie_list = []

# Fetch movie elements (IMDb 2025 layout)
items = browser.find_elements(By.XPATH, "//ul[contains(@class,'ipc-metadata-list')]/li")
print("Total movies detected:", len(items))

rank_no = 1

for movie in items:
    try:
        # Title
        name = movie.find_element(By.XPATH, ".//h3").text

        # Year
        release_year = movie.find_element(By.XPATH, ".//span[contains(text(),'(')]").text

        # Rating
        imdb_score = movie.find_element(By.XPATH, ".//span[contains(@class,'ipc-rating-star--rating')]").text

        # Append to list
        movie_list.append({
            "Rank": rank_no,
            "Title": name,
            "Year": release_year,
            "IMDb Rating": imdb_score
        })

        rank_no += 1

    except:
        continue

browser.quit()

# Convert to DataFrame
output_df = pd.DataFrame(movie_list)

# Save file
output_df.to_csv("imdb_top250.csv", index=False)
print("File saved: imdb_top250.csv")