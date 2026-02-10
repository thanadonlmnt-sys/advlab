import yt_dlp

def download_youtube(url):
    options = {
        'format': 'best',
        'outtmpl': '%(title)s.%(ext)s'
    }

    with yt_dlp.YoutubeDL(options) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    link = input("ใส่ลิงก์ YouTube: ")
    download_youtube(link)
    print("ดาวน์โหลดเสร็จแล้ว!")
