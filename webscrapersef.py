import csv
import requests
from bs4 import BeautifulSoup

headers = {"User-Agent": "Mozilla/5.0"}

url = input("Please enter the url you want to scrape: ")

# 1. Send the request
response = requests.get(url, headers=headers, timeout=5)

# 2. FIX: Create the 'soup' object BEFORE searching it
soup = BeautifulSoup(response.text, "html.parser")

# 3. FIX: Find the elements after 'soup' is defined
formula_elements = soup.find_all("div", class_="Formula")

# 4. FIX: Corrected file name and newline argument
with open("Formula.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    # Write a header row for your CSV
    writer.writerow(["Driver Text"])

    # 5. FIX: Loop through the list, and extract from the loop variable
    for driver in formula_elements:
        span_element = driver.find("span", class_="Text")

        # 6. Safety check in case a <div> doesn't have this <span>
        if span_element:
            text = span_element.text.strip()
            print(text)
            # 7. Write the data to the CSV file
            writer.writerow([text])