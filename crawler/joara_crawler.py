from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import re, time, random
from .base_crawler import BaseCrawler


def parse_count(text: str) -> int:
    """조아라에서 표시되는 숫자 문자열을 정수로 변환"""
    text = text.strip().replace(",", "")
    if text in ["0만", "0.0만"]:
        return 0
    if "만" in text:
        num = float(re.sub(r"[^0-9.]", "", text))
        return int(num * 10000)
    return int(re.sub(r"[^0-9]", "", text)) if re.search(r"\d", text) else 0


class JoaraCrawler(BaseCrawler):
    """조아라 작품의 총/회차별 지표를 수집하는 크롤러"""

    def __init__(self, url: str):
        super().__init__(url)
        self.driver = None

    def fetch(self):
        # ✅ 크롬 옵션 설정 (데스크톱 모드 + 빠른 렌더링)
        options = Options()
        options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--window-size=1920,1080")
        options.add_argument(
            "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        options.add_argument("accept-language=ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7")
        options.add_argument("referer=https://www.joara.com/")

        # ✅ 크롬 드라이버 자동 관리
        self.driver = webdriver.Chrome(ChromeDriverManager().install(), options=options)
        self.driver.get(self.url)

        # ✅ 초기 렌더링 대기
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".book-info"))
        )

        # ✅ 회차 목록 로딩 대기
        try:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".episode-items"))
            )
        except Exception:
            time.sleep(3)  # 느린 네트워크 대비 추가 대기

        # ✅ 스크롤 다운으로 전체 회차 로딩
        last_height = 0
        max_scrolls = 50
        for _ in range(max_scrolls):
            new_height = self.driver.execute_script("return document.body.scrollHeight")
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(random.uniform(1.5, 2.8))  # 자연스러운 랜덤 대기
            updated_height = self.driver.execute_script("return document.body.scrollHeight")
            if updated_height == new_height:
                break
            last_height = updated_height

        html = self.driver.page_source
        self.driver.quit()
        return html

    def parse(self, html: str):
        soup = BeautifulSoup(html, "lxml")

        # ✅ 작품 기본 정보
        title = soup.select_one(".book-info .title").text.strip() if soup.select_one(".book-info .title") else "Untitled"

        # ✅ 총 지표
        total_views = parse_count(soup.select_one(".book-info .scale .item:nth-of-type(1) .num").text)
        total_likes = parse_count(soup.select_one(".book-info .scale .item:nth-of-type(2) .num").text)
        interest = parse_count(soup.select_one(".book-info [data-testid='joa-book-favorite'] .num").text)
        total_comments = parse_count(soup.select_one(".book-info [data-testid='joa-book-comments'] .num").text)

        # ✅ 회차별 수집
        episodes = []
        for ep in soup.select(".episode-items"):
            ep_title = ep.select_one(".chapter-tt p")
            ep_title = ep_title.text.strip() if ep_title else "Untitled"

            ep_date = ep.select_one(".caption span:nth-of-type(1)")
            ep_date = ep_date.text.strip() if ep_date else ""

            ep_views = parse_count(ep.select_one(".caption .i-eye em").text) if ep.select_one(".caption .i-eye em") else 0
            ep_likes = parse_count(ep.select_one(".caption .i-like em").text) if ep.select_one(".caption .i-like em") else 0
            ep_comments = parse_count(ep.select_one(".caption .i-messages em").text) if ep.select_one(".caption .i-messages em") else 0

            episodes.append({
                "title": ep_title,
                "date": ep_date,
                "views": ep_views,
                "likes": ep_likes,
                "comments": ep_comments
            })

        # ✅ 회차별 합계
        calculated_total_views = sum(e["views"] for e in episodes)
        calculated_total_likes = sum(e["likes"] for e in episodes)
        calculated_total_comments = sum(e["comments"] for e in episodes)

        # ✅ 결과 데이터 구조
        self.data = {
            "title": title,
            "platform": "조아라",
            "total": {
                "views": {
                    "provided": total_views,
                    "calculated": calculated_total_views
                },
                "likes": {
                    "provided": total_likes,
                    "calculated": calculated_total_likes
                },
                "interest": interest,
                "comments": {
                    "provided": total_comments,
                    "calculated": calculated_total_comments
                }
            },
            "episodes": episodes,
            "timestamp": self.timestamp
        }

    def extract_metrics(self):
        return self.data
