import os
import re
import time
import requests
from bs4 import BeautifulSoup
import img2pdf


class Book118Crawler:
    def __init__(self, target_url):
        self.session = requests.Session()
        self.base_url = target_url
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Referer": self.base_url
        }
        self.doc_id = None
        self.total_pages = 0
        self.image_urls = []

    def _get_doc_info(self):
        """获取文档元数据"""
        try:
            response = self.session.get(self.base_url, headers=self.headers)
            response.raise_for_status()

            # 提取关键参数
            self.doc_id = re.search(r"docId = '(\d+)'", response.text).group(1)
            page_info = re.search(r"pageCount = (\d+)", response.text).group(1)
            self.total_pages = int(page_info)
            return True
        except Exception as e:
            print(f"[错误] 元数据获取失败: {str(e)}")
            return False

    def _generate_image_urls(self):
        """生成图片下载链接"""
        try:
            base_img_url = f"https://openapi.book118.com/getPreview.html?project_id=1&aid={self.doc_id}&view_token=&page="
            self.image_urls = [f"{base_img_url}{p}" for p in range(1, self.total_pages + 1)]
            return True
        except Exception as e:
            print(f"[错误] 链接生成失败: {str(e)}")
            return False

    def _download_images(self, output_dir="exams"):
        """批量下载图片"""
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        for idx, url in enumerate(self.image_urls):
            try:
                response = self.session.get(url, headers=self.headers, stream=True)
                response.raise_for_status()

                file_path = os.path.join(output_dir, f"page_{idx + 1:03d}.jpg")
                with open(file_path, 'wb') as f:
                    for chunk in response.iter_content(2048):
                        f.write(chunk)
                print(f"√ 成功下载第 {idx + 1}/{self.total_pages} 页")
                time.sleep(1.5)  # 请求间隔控制
            except Exception as e:
                print(f"× 页面 {idx + 1} 下载失败: {str(e)}")

    def _create_pdf(self, output_dir="exams"):
        """生成PDF文件"""
        try:
            images = sorted(
                [os.path.join(output_dir, f) for f in os.listdir(output_dir) if f.endswith(".jpg")],
                key=lambda x: int(x.split('_')[1].split('.')[0])
            )
            with open("中考试卷.pdf", "wb") as pdf_file:
                pdf_file.write(img2pdf.convert(images))
            print("PDF文件生成完成")
        except Exception as e:
            print(f"PDF生成失败: {str(e)}")

    def execute(self):
        """执行爬虫"""
        if self._get_doc_info():
            if self._generate_image_urls():
                self._download_images()
                self._create_pdf()
                print("任务完成")


if __name__ == "__main__":
    # 使用示例
    target_url = "https://max.book118.com/html/2025/0118/7052000003010025.shtm"

    # 法律声明
    print("*" * 60)
    print("* 本工具仅用于技术研究，下载内容24小时内需删除")
    print("* 使用前请确认符合网站服务条款及相关法律法规")
    print("*" * 60)

    crawler = Book118Crawler(target_url)
    crawler.execute()