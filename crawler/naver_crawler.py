from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import re, time, random, os
from datetime import datetime
from .base_crawler import BaseCrawler


class NaverWebnovelCrawler(BaseCrawler):
    """네이버 웹소설 작품의 총/회차별 지표를 수집하는 크롤러"""

    BASE_URL = "https://novel.naver.com"

    def __init__(self, url: str, save_html: bool = True):
        super().__init__(url)
        self.driver = None
        self.save_html = save_html
        self.pages_html = []  # 여러 페이지를 수집해야 함


    # 1) 페치(fetch)
    def fetch(self):
        print("[INFO] Naver 페이지 렌더링 시작")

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

        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=options)

        # 첫 페이지
        current_url = self.url
        page_num = 1

        while True:
            print(f"[INFO] 페이지 {page_num} 요청 중: {current_url}")
            self.driver.get(current_url)

            # 회차 목록 로딩 대기
            try:
                WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "ul.list_type2"))
                )
            except Exception:
                print("[WARN] 회차 목록 로딩 느림 → 추가 대기")
                time.sleep(2)

            html = self.driver.page_source
            self.pages_html.append(html)

            if self.save_html:
                try:
                    os.makedirs("outputs/html_snapshots", exist_ok=True)

                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

                    # 제목 가져오기 (파일명 안정화)
                    soup_temp = BeautifulSoup(html, "lxml")
                    title_el = soup_temp.select_one("h2.title")
                    raw_title = title_el.text.strip() if title_el else "naver_novel"
                    safe_title = re.sub(r'[\\/*?:"<>|]', "", raw_title)[:30]

                    filename = f"naver_{safe_title}_{timestamp}_page{page_num}.html"
                    filepath = os.path.join("outputs/html_snapshots", filename)

                    with open(filepath, "w", encoding="utf-8") as f:
                        f.write(html)

                    print(f"[SAVE] HTML 스냅샷 저장됨 → {filepath}")

                except Exception as e:
                    print(f"[ERROR] HTML 저장 실패: {e}")

            soup = BeautifulSoup(html, "lxml")

            next_page = soup.select_one(".default_paging strong + a")

            if not next_page:  # 다음 페이지가 없으면 종료
                print(f"[DONE] 마지막 페이지 도달 ({page_num})")
                break

            next_href = next_page["href"]
            current_url = self.BASE_URL + next_href
            page_num += 1

            time.sleep(random.uniform(1.0, 1.8))

        print("[INFO] 전체 페이지 수집 완료:", len(self.pages_html))
        self.driver.quit()
        return self.pages_html


    # 2) 파싱(parse)
    def parse(self, html_pages):
        print("[INFO] HTML 파싱 시작")

        first_soup = BeautifulSoup(html_pages[0], "lxml")

        self.title = first_soup.select_one("h2.title").text.strip()
        self.author = first_soup.select_one(".info_area .info_group .item a.link").text.strip()

        rating_el = first_soup.select_one(".score_area")
        self.rating = float(rating_el.text.replace("별점", "").strip()) if rating_el else 0.0

        # 좋아요 추출
        like_el = first_soup.select_one(".u_likeit_module .u_cnt")
        if like_el:
            raw = like_el.get("data-count", like_el.text)
            digits = re.sub(r"[^0-9]", "", raw)
            self.likes = int(digits) if digits else 0
        else:
            self.likes = 0

        fav_el = first_soup.select_one("#concernCount")
        self.favorites = int(fav_el.text.strip()) if fav_el else 0

        review_el = first_soup.select_one("#reviewCommentCnt")
        self.reviews = int(review_el.text.strip()) if review_el else 0

        # ---- (2) 회차별 파싱 ----
        episodes = []
        total_views = 0
        total_comments = 0

        for page_html in html_pages:
            soup = BeautifulSoup(page_html, "lxml")
            li_list = soup.select("ul.list_type2.v3.league_num > li.volumeComment")

            for li in li_list:
                no = int(li.get("value"))
                a_tag = li.select_one("a.list_item")
                url = self.BASE_URL + a_tag["href"]

                title = li.select_one("p.subj").text.strip()

                rating_raw = li.select_one("span.score_area")
                rating = float(rating_raw.text.replace("별점", "").strip()) if rating_raw else 0.0

                comments = int(li.select_one("span.count .num").text.strip())

                # 조회수
                count_list = li.select("span.count")
                views = 0
                if len(count_list) >= 2:
                    views = int(count_list[1].text.replace("조회", "").strip())

                date = li.select_one("span.date").text.strip()

                episodes.append({
                    "no": no,
                    "title": title,
                    "url": url,
                    "rating": rating,
                    "views": views,
                    "comments": comments,
                    "date": date
                })

                total_views += views
                total_comments += comments


        self.episodes = sorted(episodes, key=lambda x: x["no"], reverse=True)

        # ---- 최종 저장 ----
        self.data = {
            "title": self.title,
            "author": self.author,
            "platform": "네이버",
            "total_episodes": len(self.episodes),

            "metrics": {
                "likes": self.likes,
                "favorites": self.favorites,
                "reviews": self.reviews,
                "rating": self.rating,
                "total_views": total_views,
                "total_comments": total_comments,
            },

            "episodes": self.episodes,
            "collected_at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        }

        print("[INFO] HTML 파싱 완료")

    def extract_metrics(self):
        """조아라와 동일한 데이터 구조 형태로 반환"""
        print("[INFO] 데이터 추출 완료")

        data = {
            "title": self.data["title"],
            "author": self.data["author"],
            "platform": "네이버",
            "timestamp": self.data["collected_at"],

            "total": {
                "views": {
                    "calculated": self.data["metrics"]["total_views"]
                },
                "likes": {
                    "provided": None,
                    "calculated": self.data["metrics"]["likes"]
                },
                "interest": self.data["metrics"]["favorites"],
                "reviews": self.data["metrics"]["reviews"],
                "comments": {
                    "calculated": self.data["metrics"]["total_comments"]
                },
                "rating": self.data["metrics"]["rating"]
            },

            "episodes": self.data["episodes"]
        }

        return data
