# Tải video

Trang web nhỏ để tải video (MP4) hoặc nhạc (MP3) từ YouTube, TikTok, Facebook, Instagram, X và các trang khác mà [yt-dlp](https://github.com/yt-dlp/yt-dlp) hỗ trợ.

## Cài đặt

Cần có Python 3.10+, [ffmpeg](https://ffmpeg.org/) và [Node.js](https://nodejs.org/) 22+ (hoặc Deno).

Trên Windows: bấm đúp `start.bat`. Lần đầu nó tự cài thư viện, sau đó tự mở trang web. Đóng cửa sổ đen là tắt.

Hệ điều hành khác:

```
pip install -r requirements.txt
python app.py
```

Mở http://127.0.0.1:5000, dán link rồi bấm **Tải xuống**.

## Lưu ý

- Nếu một trang bỗng không tải được, cập nhật yt-dlp: xóa thư mục `.venv` rồi chạy lại `start.bat`, hoặc `pip install -U "yt-dlp[default,curl-cffi]"`
- Video riêng tư hoặc cần đăng nhập sẽ không tải được.
- App chỉ chạy trên máy của bạn, không chạy được trên GitHub Pages.
- Chỉ tải nội dung bạn có quyền tải.
