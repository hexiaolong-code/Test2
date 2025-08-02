import requests
from bs4 import BeautifulSoup

def get_novel_info(novel_url):
    # 发送请求获取网页内容
    response = requests.get(novel_url)
    soup = BeautifulSoup(response.text, 'html.parser')

    # 解析网页内容获取小说信息
    novel_info = {}
    title_tag = soup.find('h1', class_='title')
    if title_tag:
        novel_info['title'] = title_tag.text
    else:
        novel_info['title'] = 'Unknown'

    author_tag = soup.find('p', class_='author')
    if author_tag:
        novel_info['author'] = author_tag.text
    else:
        novel_info['author'] = 'Unknown'

    summary_tag = soup.find('div', class_='summary')
    if summary_tag:
        novel_info['summary'] = summary_tag.text
    else:
        novel_info['summary'] = 'Unknown'

    return novel_info

def main():
    # 输入小说链接
    novel_url = input("请输入小说链接：")

    # 获取小说信息
    novel_info = get_novel_info(novel_url)

    # 打印小说信息
    print("小说标题：", novel_info['title'])
    print("作者：", novel_info['author'])
    print("简介：", novel_info['summary'])

if __name__ == "__main__":
    main()

