import time
from selenium import webdriver
from bs4 import BeautifulSoup
import pandas as pd
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

url = 'https://www.tokopedia.com/search?st=&q=baut&srp_component_id=02.01.00.00&srp_page_id=&srp_page_title=&navsource='
driver = webdriver.Chrome()
driver.get(url)

# Input jumlah halaman yang ingin di-scrape
max_pages_to_scrape = int(input("Masukkan jumlah halaman yang ingin di-scrape: "))

data = []

for page_number in range(1, max_pages_to_scrape + 1):
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "#zeus-root")))
    time.sleep(2)
    
    # Mekanik scroll
    if page_number == 1:
        scroll_count = 24
    else:
        scroll_count = 22
    for _ in range(scroll_count):
        driver.execute_script("window.scrollBy(0, 250)")
        time.sleep(1)

    # Parsing HTML dengan BeautifulSoup
    soup = BeautifulSoup(driver.page_source, "html.parser")

    # Pengambilan data
    for item in soup.find_all('div', class_='css-1asz3by'):
        nama_produk = item.find('div', class_='css-3um8ox').text
        harga = item.find('div', class_='css-h66vau').text
        rating = item.find('span', class_='css-t70v7i').text if item.find('span', class_='css-t70v7i') else ''
        terjual = item.find('span', class_='css-1sgek4h').text if item.find('span', class_='css-1sgek4h') else ''
        for item2 in item.findAll('div',class_='css-1rn0irl'):
            lokasi = item2.findAll('span',class_='css-1kdc32b')[0].text
            toko = item2.findAll('span',class_='css-1kdc32b')[1].text

            data.append((toko, lokasi, nama_produk, harga, terjual, rating))

    # Mekanik klik halaman berikutnya
    next_button = driver.find_element(By.CSS_SELECTOR, "button[aria-label^='Laman berikutnya']")
    if next_button.get_attribute("aria-disabled") == "true":
        print(f"Mencapai halaman terakhir ({page_number}), scraping selesai.")
        break
    else:
        next_button.click()

driver.quit()

df = pd.DataFrame(data, columns=['Toko', 'Lokasi', 'Nama Barang', 'Harga', 'Terjual', 'Rating'])
print(df)

# Simpan ke excel
df.to_csv('Project_Utama.csv', index=False)
print('Data Tersimpan')
