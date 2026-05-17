import requests
from fake_headers import Headers
from bs4 import BeautifulSoup

# Определяем список ключевых слов:
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

# Ссылка на свежие статьи Хабра
URL = 'https://habr.com/ru/articles/'

# Подключение к сайту
headers = Headers(browser='chrome', os='win').generate()
response = requests.get(URL, headers=headers)

# Передаем HTML-код в BeautifulSoup
soup = BeautifulSoup(response.text, features='lxml')

# Находим все статьи через CSS-селектор
articles_list = soup.select('article')

# Перебираем каждую статью
for article in articles_list:

    # 1. Извлекаем заголовок и относительную ссылку
    title_element = article.select_one('h2.tm-title_h2 a.tm-title__link')
    if not title_element:
        continue

    # Достаем текст названия статьи
    title = title_element.text.strip()

    # Формируем ссылку статьи
    link = 'https://habr.com' + title_element['href']

    # 2. Извлекаем дату публикации
    date_element = article.select_one('time')
    if date_element:
        date = date_element.text.strip()
    else:
        date = "Дата не указана"

    # 3. Извлекаем текст превью
    preview_element = article.select_one('.article-formatted-body') or article.select_one('.lead')
    if preview_element:
        preview_text = preview_element.text.strip()
    else:
        preview_text = ""

    # Объединяем превью-информацию для поиска
    full_preview_info = f"{title} {preview_text}".lower()

    # 4. Проверяем наличие ключевых слов
    for keyword in KEYWORDS:
        if keyword.lower() in full_preview_info:
            # Выводим в консоль строго по формату задания
            print(f"{date} – {title} – {link}")
            break
