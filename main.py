from time import sleep

from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

def wait_element(browser, delay=5, by=By.CSS_SELECTOR, value=None):
    return WebDriverWait(browser, delay).until(
        EC.presence_of_element_located((by, value))
    )     
        
        
KEYWORDS = ['игры', 'фото', 'разработка', 'python', 'IT']

         
driver = Chrome()
driver.get('https://habr.com/ru/articles/')
sleep(5)


article_block = driver.find_element(By.CSS_SELECTOR, 'div.tm-articles-subpage')
article_list = article_block.find_elements(By.CSS_SELECTOR, 'article.tm-articles-list__item')


data = []
for article in article_list:
    date = wait_element(article, value= 'time').get_attribute('title')
    title = wait_element(article, value= 'h2.tm-title.tm-title_h2').text.strip()
    link = wait_element(article, value= 'h2.tm-title.tm-title_h2 a').get_attribute('href')
    preview = wait_element(article, value= 'div.article-formatted-body.article-formatted-body_version-2').text.strip()

    found = False
    for keyword in KEYWORDS:
        if keyword.lower() in title.lower() or keyword.lower() in preview.lower():
            found = True

    if found:
        data.append({
            'date': date,
            'title': title,
            'link': link,
            'preview': preview
        })

for elem in data:
    print(f"Дата: {elem['date']} - Заголовок: {elem['title']} - Ссылка: {elem['link']} \n Превью: {elem['preview']}")
    print('---' * 20) 
print(f'По данному фильтру нашлось {len(data)} статей')

