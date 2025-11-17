from bs4 import BeautifulSoup
import re
from .base_crawler import BaseCrawler


def parse_count(text: str) -> int:
    """텍스트 내 숫자만 추출하여 정수로 변환"""
    if not text:
        return 0
    text = text.strip().replace(",", "")
    match = re.findall(r"\d+", text)
    return int(match[0]) if match else 0


def parse_star_value(tag):
    """별점 HTML(<span class='score_area'>...</span>)에서 숫자만 정확히 추출"""
    if not tag:
        return 0.0
    text = tag.get_text(separator="", strip=True)
    text = re.sub(r"[^0-9.]", "", text)  # '별점' 등 비숫자 제거
    try:
        return float(text)
    except ValueError:
        return 0.0


class NaverWebnovelCrawler(BaseCrawler):
    """네이버 웹소설(도전/자유연재) 크롤러"""

    def __init__(self, url: str):
        super().__init__(url)
        self.html = None

    def fetch(self):
        """HTML 요청 (requests 기반, 정적 HTML 테스트용)"""
        import requests
        res = requests.get(self.url)
        res.raise_for_status()
        self.html = res.text
        return self.html

    def parse(self, html: str):
        """HTML을 파싱하여 작품 정보 및 지표 추출"""
        soup = BeautifulSoup(html, "lxml")

        # [1] 작품 기본 정보
        title_tag = soup.select_one(".info_area .title")
        author_tag = soup.select_one(".info_area .info_group a.link")
        summary_tag = soup.select_one("#summaryText")
        star_tag = soup.select_one(".info_area .score_area")

        title = title_tag.text.strip() if title_tag else "Untitled"
        author = author_tag.text.strip() if author_tag else ""
        summary = summary_tag.text.strip() if summary_tag else ""
        overall_rating = parse_star_value(star_tag)

        # 회차 수
        episode_count = 0
        episode_tag = soup.select_one("div.cont_sub h3.title .past_number")
        if episode_tag:
            episode_count = parse_count(episode_tag.get_text())



        # [2] 작품 전체 지표
        hearts_tag = soup.select_one("ul.section_function em.u_cnt")
        interest_tag = soup.select_one("ul.section_function #concernCount")
        reviews_tag = soup.select_one("ul.section_function #reviewCommentCnt")

        hearts = parse_count(hearts_tag.get_text(strip=True)) if hearts_tag else 0
        interest = parse_count(interest_tag.get_text(strip=True)) if interest_tag else 0
        reviews = parse_count(reviews_tag.get_text(strip=True)) if reviews_tag else 0

        # [3] 회차별 데이터
        episodes = []
        total_views = 0
        total_comments = 0
        rating_sum = 0

       #recentNovel 영역 제거
        recent_section = soup.select_one("#recentNovel")
        if recent_section:
            recent_section.decompose()

        # 회차 목록
        for li in soup.select("ul.list_type2.v3.league_num > li.volumeComment"):
            title_el = li.select_one(".list_info .subj")
            ep_title = title_el.text.strip() if title_el else "Untitled"

            ep_rating = parse_star_value(li.select_one(".score_area"))

            comment_el = li.select_one(".rating .count span.num")
            ep_comments = parse_count(comment_el.text) if comment_el else 0

            view_el = None
            for c in li.select(".rating .count"):
                if "조회" in c.text:
                    view_el = c
                    break
            ep_views = parse_count(view_el.text) if view_el else 0

            date_el = li.select_one(".rating .date")
            ep_date = date_el.text.strip() if date_el else ""

            total_views += ep_views
            total_comments += ep_comments
            rating_sum += ep_rating

            episodes.append({
                "title": ep_title,
                "date": ep_date,
                "views": ep_views,
                "rating": ep_rating,
                "comments": ep_comments,
            })

        # [4] 결과 데이터 구조
        self.data = {
            "title": title,
            "author": author,
            "platform": "네이버",
            "summary": summary,
            "episode_count": episode_count,
            "total": {
                "views": {"calculated": total_views},
                "hearts": hearts,
                "interest": interest,
                "reviews": reviews,
                "comments": {"calculated": total_comments},
                "rating": overall_rating
            },
            "episodes": episodes,
            "timestamp": self.timestamp
        }

    def extract_metrics(self):
        return self.data
