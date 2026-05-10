import requests
import csv
import time
from requests.exceptions import ConnectionError, Timeout, RequestException
from bs4 import BeautifulSoup

def parse_news_site():
    """
    Парсит главную страницу Hacker News и сохраняет новости в CSV и TXT файлы.

    Функция выполняет GET-запрос к https://news.ycombinator.com,
    извлекает заголовки, ссылки, рейтинг, авторов и количество комментариев
    для первых 10 новостей, выводит их в консоль и сохраняет в файлы
    news.csv и news.txt.

    Returns:
        None: Функция ничего не возвращает, только выводит результаты в консоль
        и сохраняет данные в файлы.

    """
    url = "https://news.ycombinator.com"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept-Language': 'en-US,en;q=0.9'
    }

    try:
        print("=" * 40)
        print("Парсинг новостного сайта")
        print("=" * 40)

        print(f"\nОтправка GET-запроса к {url}")
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        print(f"Статус-код: {response.status_code}")
        print(f"Кодировка: {response.encoding}")
        print(f"Размер ответа: {len(response.content)} байт")

        soup = BeautifulSoup(response.text, 'lxml')

        news_items = soup.find_all('tr', class_='athing')
        print(f"\nНайдено новостей: {len(news_items)}")

        news_data = []
        print("\n" + "=" * 40)
        print("Новости:")
        print("=" * 40)

        for i, item in enumerate(news_items[:10], 1):
            title_line = item.find('span', class_='titleline')
            if title_line:
                link_tag = title_line.find('a')
                title = link_tag.text if link_tag else "Без заголовка"
                link = link_tag.get('href') if link_tag else ""

                if link and not link.startswith('http'):
                    if link.startswith('item?id='):
                        link = f"https://news.ycombinator.com/{link}"
                    else:
                        link = url + '/' + link.lstrip('/')

                subtext = item.find_next_sibling('tr')
                if subtext:
                    score = subtext.find('span', class_='score')
                    score_text = score.text if score else "0 points"
                    author = subtext.find('a', class_='hnuser')
                    author_text = author.text if author else "Unknown"
                    comments = subtext.find_all('a')[-1]
                    comments_text = comments.text if comments else "0 comments"
                else:
                    score_text = "0 points"
                    author_text = "Unknown"
                    comments_text = "0 comments"

                print(f"\n{i}. {title}")
                print(f"   Ссылка: {link}")
                print(f"   {score_text} | Автор: {author_text} | {comments_text}")

                news_data.append({
                    'title': title,
                    'link': link,
                    'score': score_text,
                    'author': author_text,
                    'comments': comments_text
                })

        filename_csv = 'news.csv'
        with open(filename_csv, 'w', encoding='utf-8-sig', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Заголовок', 'Ссылка', 'Рейтинг', 'Автор', 'Комментарии'])
            for news in news_data:
                writer.writerow([news['title'], news['link'], news['score'], news['author'], news['comments']])

        print(f"\nДанные сохранены в файл '{filename_csv}' ({len(news_data)} записей)")

        filename_txt = 'news.txt'
        with open(filename_txt, 'w', encoding='utf-8') as f:
            f.write("НОВОСТИ С HACKER NEWS\n")
            f.write("=" * 50 + "\n\n")
            for news in news_data:
                f.write(f"Заголовок: {news['title']}\n")
                f.write(f"Ссылка: {news['link']}\n")
                f.write(f"{news['score']} | Автор: {news['author']} | {news['comments']}\n")
                f.write("-" * 50 + "\n")

        print(f"\nДанные сохранены в файл '{filename_txt}' ({len(news_data)} записей)")
        time.sleep(2)

    except ConnectionError as conn_err:
        print(f"Ошибка подключения: {conn_err}")
    except Timeout as timeout_err:
        print(f"Превышен таймаут: {timeout_err}")
    except RequestException as req_err:
        print(f"Ошибка при запросе: {req_err}")
    except Exception as err:
        print(f"Непредвиденная ошибка: {err}")

if __name__ == "__main__":
    parse_news_site()
