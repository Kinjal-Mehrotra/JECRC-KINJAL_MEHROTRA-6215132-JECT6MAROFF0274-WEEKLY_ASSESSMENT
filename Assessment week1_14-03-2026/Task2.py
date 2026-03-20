#Question 2 - Wikipedia actions
# 1. Write a Python script using Selenium. 
# 2. Navigate to https://www.wikipedia.org/
#  3. Find the search input field.
#  4. Find the "English" language. 
# 5. Find the main Wikipedia logo image. 
# 6. Count how many language links are present in the central block (Hint: inspect the common container and look for tags within it).Use find_elements and print the count.
#  7. Navigate back to the previous page 
#  8. Navigate forward. 
# 9. Refresh the page. 
# 10. Print the final page title. 
# 11. Quit the browser.

from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

#navigating to the website
opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
# opts.add_argument("--headless")
driver=webdriver.Chrome(options=opts)
driver.get('https://www.wikipedia.org/')
driver.maximize_window()
sleep(3)

#find search input field
search_field=driver.find_element(By.ID,'searchInput')
print("Found search input field")

#find english language
english=driver.find_element(By.XPATH,'//div[@lang="en"]/a/strong')
print("Found english language")

#Finding the wikipedia logo image
logo=driver.find_element(By.XPATH,'//div[@class="central-textlogo"]/descendant::span[contains(text(),"Wikipedia")]')
print("Found the wikipedia logo image")

#finding the languages in central block
languages=driver.find_elements(By.XPATH,'//nav[@class="central-featured"]/div')
print(f"Total languages in the central block: {len(languages)}")

#navigate back to the previous page 
driver.back()
sleep(1)

#navigating forward
driver.forward()
sleep(1)

#refreshing the page
driver.refresh()
sleep(1)

#printing final page title
print(driver.title)

#quiting the browser
driver.quit()
