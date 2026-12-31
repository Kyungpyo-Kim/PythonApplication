import subprocess
import sys
from urllib.parse import urlparse

import pyperclip


def is_valid_url(url):
    try:
        result = urlparse(url)
        # URL의 스키마와 네트워크 위치(host)가 있어야 유효한 URL
        return all([result.scheme in ["http", "https"], result.netloc])
    except ValueError:
        return False


def download(url, mp3=False):
    try:
        # yt-dlp 명령어 설정
        command = ["yt-dlp", "-f", "bestvideo+bestaudio/best"]
        if mp3:
            command += ["-x", "--audio-format", "mp3", "--audio-quality", "0"]

        command += [url]

        # 명령어 실행
        process = subprocess.Popen(
            command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
        )

        # 실시간 출력
        for line in process.stdout:
            print("INFO", line.strip())  # 진행사항 출력

        process.wait()

        if process.returncode == 0:
            print(f"MP3 파일이 성공적으로 다운로드되었습니다: {url}")
        else:
            print(f"다운로드 중 오류가 발생했습니다. 오류 코드: {process.returncode}")

    except Exception as e:
        print(f"오류가 발생했습니다: {e}")


if __name__ == "__main__":
    # print("download from youtube")
    # url = pyperclip.paste()
    # if not url:
    #     print("클립보드에 URL이 없습니다.")
    #     sys.exit(1)

    # if not is_valid_url(url):
    #     print(f"유효하지 않은 URL입니다: {url}")
    #     sys.exit(1)
    # print(f"유효한 URL입니다: {url}")

    # download(url)
    # download("https://youtu.be/vxw7scjnMD8?si=8jlL7-QKWO8duRS8", mp3=True)

    urls = [
        "https://youtu.be/-gLFCGQfhDc",
        "https://youtu.be/18wjGht8Gd4",
    ]
    for url in urls:
        download(url, mp3=True)

    # urls = [
    #     "https://youtu.be/A_SjfZ5jF_8?si=t87Caei6LnUBXTLg",
    #     "https://youtu.be/aPtiWMuS_II?si=_ZdduIYP2GBoHblE",
    # ]

    # for url in urls:
    #     download(url, mp3=True)
