import json
from time import sleep
from pprint import pprint

from selenium.webdriver import Chrome, ChromeOptions, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

def wait_element(browser, delay=5, by=By.CSS_SELECTOR, value=None):
    return WebDriverWait(browser, delay).until(
        EC.presence_of_element_located((by, value))
    )     
        
        
           
driver = Chrome()
driver.get('https://habr.com/ru/articles/')
sleep(5)


article_block = driver.find_element(By.CSS_SELECTOR, 'div.tm-articles-list')
article_list = article_block.find_elements(By.CSS_SELECTOR, 'div.article-snippet')

links = []
for article in article_list:
    link_div = wait_element(article, value='h2.tm-title.tm-title_h2')
    link = wait_element(link_div, value='a').get_attribute('href')
    links.append(link)
    
data = []
for link in links:
    driver.get(link)
    
    tittle = wait_element(driver, value= 'h2').text.strip()
    time = wait_element(driver, value= 'time').get_attribute('title')
    text = wait_element(driver, value='div.article-formatted-body.article-formatted-body_version-2').text.strip()
    
    data.append({
        'tittle': tittle,
        'link': link,
        'time': time,
        'text': text
    })

with open('fresh_post.json', 'w', encoding= 'UTF-8') as f:
    json.dump(data, f, ensure_ascii=False, indent= 2)