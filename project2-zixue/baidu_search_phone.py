import requests
from bs4 import BeautifulSoup

def baidu_search(keyword):
    # 设置请求头模拟浏览器访问
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    # 构造搜索URL
    search_url = f"https://www.baidu.com/s?wd={keyword}"
    
    try:
        # 发送HTTP请求
        response = requests.get(search_url, headers=headers)
        response.raise_for_status()  # 检查请求是否成功
        
        # 解析HTML内容
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 提取搜索结果
        results = []
        for item in soup.select('.result.c-container'):
            title = item.select_one('h3 a').text.strip()
            link = item.select_one('h3 a')['href']
            brief = item.select_one('.c-abstract') or item.select_one('.content-right_8Zs40')
            brief = brief.text.strip() if brief else "无简介"
            
            results.append({
                'title': title,
                'link': link,
                'brief': brief
            })
        
        return results
    
    except requests.exceptions.RequestException as e:
        print(f"请求失败: {e}")
        return []

if __name__ == "__main__":
    keyword = "手机"
    search_results = baidu_search(keyword)
    
    print(f"百度搜索 '{keyword}' 结果:")
    print("="*50)
    for i, result in enumerate(search_results[:10], 1):
        print(f"{i}. {result['title']}")
        print(f"   {result['brief']}")
        print(f"   链接: {result['link']}")
        print("-"*50)