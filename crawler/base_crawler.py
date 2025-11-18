# crawler/base_crawler.py
from abc import ABC, abstractmethod
import datetime

class BaseCrawler(ABC):
    """모든 플랫폼 크롤러의 기본 클래스"""

    def __init__(self, url: str):
        self.url = url
        self.data = {}
        self.timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @abstractmethod
    def fetch(self):
        """페이지 요청"""
        pass

    @abstractmethod
    def parse(self, html: str):
        """HTML 파싱"""
        pass

    @abstractmethod
    def extract_metrics(self):
        """데이터 구조화"""
        pass

    def run(self):
        html = self.fetch()
        self.parse(html)
        return self.extract_metrics()
