import requests
from bs4 import BeautifulSoup

urls = [
    "https://blog.naver.com/odh8164/223247155124",
    "https://blog.naver.com/ja05080/223697609855",
    "https://blog.naver.com/104204303/223764114141",
]

for url in urls:
    headers = {"User-Agent": "Mozilla/5.0", "Referer": "https://blog.naver.com"}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    # iframe (id가 "mainFrame"인 요소)를 찾습니다.
    iframe = soup.find("iframe", id="mainFrame")
    if iframe:
        iframe_src = iframe.get("src")
        # src가 절대주소가 아닐 경우 도메인을 붙여줍니다.
        if not iframe_src.startswith("http"):
            iframe_src = "https://blog.naver.com" + iframe_src

        iframe_response = requests.get(iframe_src, headers=headers)
        iframe_soup = BeautifulSoup(iframe_response.text, "html.parser")
        content = iframe_soup.find("div", class_="se-main-container")
        if content:
            print(content.get_text(strip=True))
        else:
            print("본문을 찾을 수 없습니다.")
    else:
        print("iframe을 찾을 수 없습니다.")
