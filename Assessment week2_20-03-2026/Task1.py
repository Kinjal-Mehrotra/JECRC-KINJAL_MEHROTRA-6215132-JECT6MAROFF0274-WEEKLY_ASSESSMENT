# ## Task 1
# ### Automation script for amazon.com
# Open Amazon
# Verify page title and current URL
# Locate the category dropdown (next to search bar)
# Select "Books" using Select class
# Enter "Harry Potter" in search and press Enter
# Use explicit wait to wait until results are visible
# Get all product titles using find_elements
# Print first 5 product names
# Click on the first product

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
driver=webdriver.Chrome(options=opts)
driver.get('https://www.amazon.in/')

assert 'amazon.in' in driver.current_url ,'Wrong url'
# assert 'Amazon' in driver.title ,'Wrong title'

#locating category and selecting books
wait=WebDriverWait(driver,10)
category=wait.until(ec.presence_of_element_located((By.ID,'searchDropdownBox')))
category_dropdown=Select(category)
category_dropdown.select_by_visible_text('Books')

search_box=wait.until(ec.presence_of_element_located((By.ID,'twotabsearchtextbox')))
search_box.send_keys('Harry Potter',Keys.ENTER)


product_titles=wait.until(ec.visibility_of_all_elements_located((By.XPATH,"//div[@role='listitem']/descendant::h2/span")))
five_products=product_titles[:5]
print("Product Names of first 5 books")
for product in five_products:
    print(product.text)

# first_product=product_titles[0]
first_product2=wait.until(ec.visibility_of_element_located((By.XPATH,"//div[@role='listitem']/descendant::h2/ancestor::a")))
first_product2.click()
