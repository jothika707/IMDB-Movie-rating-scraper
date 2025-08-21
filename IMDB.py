from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd

# Chrome options
opts = Options()
opts.add_argument("--start-maximized")
# opts.add_argument("--headless=new")  # Uncomment if you don’t want browser window

# Setup WebDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)

# IMDb Top 250 URL
url = "https://www.imdb.com/chart/top/"
driver.get(url)

# Wait for movie cards to load (new IMDb layout uses "ipc-metadata-list-summary-item")
WebDriverWait(driver, 10).until( 
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".ipc-metadata-list-summary-item"))
)

# Find all movies
movies = driver.find_elements(By.CSS_SELECTOR, ".ipc-metadata-list-summary-item")
print(f"🎬 Found {len(movies)} movies")

data = []

for i, movie in enumerate(movies[:20]):  # Change to [:250] for all movies
    try:
        # Title
        title = movie.find_element(By.CSS_SELECTOR, "h3").text.strip()

        # Year and rating are in metadata spans
        meta = movie.find_elements(By.CSS_SELECTOR, ".cli-title-metadata-item")
        year = meta[0].text if len(meta) > 0 else "N/A"

        # IMDb rating
        rating = movie.find_element(By.CSS_SELECTOR, ".ipc-rating-star").text.split()[0]

        print(f"{i+1}. {title} ({year}) ⭐ {rating}")
        data.append([title, year, rating])

    except Exception as e:
        print(f"❌ Error parsing movie {i+1}: {e}")

# Save data to CSV
df = pd.DataFrame(data, columns=["Title", "Year", "IMDb Rating"])
df.to_csv("imdb_top_movies.csv", index=False, encoding="utf-8")

print("✅ Data saved to imdb_top_movies.csv")

driver.quit()