# Question 1 - CSS Locators
#  1. Go to https://the-internet.herokuapp.com/login. 
# 2. Locate the username field using CSS Selector with Tag and name attribute. 
# 3. Locate the password field using CSS Selector with Tag and id attribute.
#  4. Locate the "Login" button using CSS Selector with Tag and type attribute.
#  5. Locate the footer link ("Elemental Selenium") using CSS Selector(descendant). 

from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

#navigating to the website
opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
driver=webdriver.Chrome(options=opts)
driver.get('https://the-internet.herokuapp.com/login')
driver.maximize_window()
sleep(3)

#locating the username field
username=driver.find_element(By.CSS_SELECTOR,'input[name="username"]')
print("Username field found")

#locating the password field 
password=driver.find_element(By.CSS_SELECTOR,'input[id="password"]')
print("Password field found")

#locating the login button
login=driver.find_element(By.CSS_SELECTOR,'button[type="submit"]')
print("login button found")

#locating the footer link
footer=driver.find_element(By.CSS_SELECTOR,'#page-footer a[href*="elementalselenium"]')
print("footer link found")
