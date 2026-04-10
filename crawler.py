from __future__ import annotations

import argparse
import json
import sys
from typing import Any

def create_driver():
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.chrome.service import Service

    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1440,1200")
    options.add_argument(
        "--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    return webdriver.Chrome(service=Service(), options=options)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Selenium으로 웹페이지를 간단히 크롤링합니다.")
    parser.add_argument(
        "url",
        nargs="?",
        help="크롤링할 대상 URL입니다.",
    )
    return parser.parse_args()


def crawl_page(url: str) -> dict[str, Any]:
    from selenium.common.exceptions import TimeoutException
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.support.ui import WebDriverWait

    driver = create_driver()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get(url)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

        menu_texts = [
            element.text.strip()
            for element in driver.find_elements(By.CSS_SELECTOR, "a")
            if element.text.strip()
        ]

        news_titles = [
            element.text.strip()
            for element in driver.find_elements(By.CSS_SELECTOR, "[class*='news'] a")
            if element.text.strip()
        ]

        return {
            "title": driver.title,
            "current_url": driver.current_url,
            "requested_url": url,
            "top_menu": menu_texts[:10],
            "news_like_links": news_titles[:10],
        }
    except TimeoutException as exc:
        raise RuntimeError(f"페이지 로딩 시간이 초과되었습니다: {url}") from exc
    finally:
        driver.quit()


if __name__ == "__main__":
    args = parse_args()
    if not args.url:
        print("error need web url")
        sys.exit(1)

    result = crawl_page(args.url)
    print(json.dumps(result, ensure_ascii=False, indent=2))
