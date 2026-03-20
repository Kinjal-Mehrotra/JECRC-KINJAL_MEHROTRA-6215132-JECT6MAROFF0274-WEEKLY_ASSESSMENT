#Question 3 - Multi site navigation
# Problem Statement: 
# Write a Selenium script that opens multiple websites sequentially, including a few e-commerce sites [souled store, nike... any], a news website, and the official Python website. The script should wait for 3 seconds before opening and later should print the title of each page. finally close the browser.  


from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep


websites=[
    'https://www.thesouledstore.com/',
    'https://www.nike.in/',
    'https://www.meesho.com/',
    'https://www.nykaa.com/',
    'https://shop.mango.com/',
    'https://www.flipkart.com/',
    'https://www.amazon.in/',
    'https://www.myntra.com/',
    'https://www.python.org/',
    'https://www.indiatoday.in/',
    'https://www.thehindu.com/',
    'https://indianexpress.com/'
    
]

for website in websites:
    driver=webdriver.Chrome()
    driver.get(website)
    driver.maximize_window()
    sleep(3)
    print(f"Title of website: {driver.title} ")
    driver.close()