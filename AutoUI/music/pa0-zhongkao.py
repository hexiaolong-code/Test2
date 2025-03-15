import os
import re
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
import img2pdf  # 需要安装：pip install img2pdf


class ExamPaperCrawler:
    def __init__(self, url):
        self.session = requests.Session()
        self.base_url = url
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Referer": self.base_url
        }
        self.doc_id = None
        self.total_pages = 0
        self.image_urls = []

    def get_doc_info(self):
        """获取文档基本信息"""
        try:
            response = self.session.get(self.base_url, headers=self.headers)
            response.raise_for_status()

            # 提取文档ID
            self.doc_id = re.search(r"var docId = '(\d+)';", response.text).group(1)

            # 提取总页数
            soup = BeautifulSoup(response.text, 'html.parser')
            page_info = soup.find('div', class_='page-info').get_text()
            self.total_pages = int(re.search(r'共(\d+)页', page_info).group(1))

            return True
        except Exception as e:
            print(f"获取文档信息失败: {str(e)}")
            return False

    def get_image_urls(self):
        """构造图片下载链接"""
        try:
            base_img_url = f"https://openapi.book118.com/getPreview.html?project_id=1&aid={self.doc_id}&view_token=&page="

            for page in range(1, self.total_pages + 1):
                self.image_urls.append(f"{base_img_url}{page}")
                time.sleep(0.5)  # 防止请求过快
            return True
        except Exception as e:
            print(f"构造图片链接失败: {str(e)}")
            return False

    def download_images(self, output_dir="output"):
        """下载所有页面图片"""
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        for idx, url in enumerate(self.image_urls):
            try:
                response = self.session.get(url, headers=self.headers, stream=True)
                response.raise_for_status()

                file_path = os.path.join(output_dir, f"page_{idx + 1:03d}.jpg")
                with open(file_path, 'wb') as f:
                    for chunk in response.iter_content(1024):
                        f.write(chunk)
                print(f"已下载第 {idx + 1}/{self.total_pages} 页")
                time.sleep(1)  # 降低请求频率
            except Exception as e:
                print(f"下载失败: {str(e)}")

    def convert_to_pdf(self, output_dir="output"):
        """将图片转换为PDF"""
        try:
            images = [os.path.join(output_dir, img)
                      for img in sorted(os.listdir(output_dir))
                      if img.endswith(".jpg")]

            with open("exam_paper.pdf", "wb") as f:
                f.write(img2pdf.convert(images))
            print("PDF文件生成完成")
        except Exception as e:
            print(f"PDF转换失败: {str(e)}")

    def run(self):
        if self.get_doc_info():
            if self.get_image_urls():
                self.download_images()
                self.convert_to_pdf()
                print("全部任务完成")


if __name__ == "__main__":
    target_url = "https://max.book118.com/html/2025/0118/7052000003010025.shtm"

    crawler = ExamPaperCrawler(target_url)
    crawler.run()