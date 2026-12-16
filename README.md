# Phân loại ảnh theo thời gian và độ tương đồng

Bài tập lớn học phần **Xử lý ảnh** — Khoa Công nghệ Thông tin, Trường Đại học Hàng hải Việt Nam (VMU).

- **Đề tài 20:** Xây dựng chương trình phân loại ảnh trong 1 thư mục ảnh dựa trên thời gian và độ tương đồng thành các thư mục con
- **Giảng viên hướng dẫn:** TS. Nguyễn Hữu Tuân
- **Sinh viên thực hiện:** Nguyễn Trọng Vinh – 95262

## Tài liệu

- [Báo cáo bài tập lớn (PDF)](docs/report.pdf)
- [Slide thuyết trình (PDF)](docs/slides.pdf)

## Tính năng chính

Chương trình sao chép thư mục ảnh đầu vào sang thư mục mới (`<tên_thư_mục>_output`), lọc các tệp ảnh hợp lệ (`.jpg`, `.jpeg`, `.png`) và hỗ trợ 3 chế độ xử lý:

1. **Phân loại theo thời gian:** Trích xuất `DateTimeOriginal` từ metadata EXIF (đối với ảnh JPG) hoặc thời gian chỉnh sửa tệp (đối với ảnh PNG / ảnh thiếu EXIF) để gom vào các thư mục `YYYY-MM-DD` (hoặc `Khong_ro_thoi_gian`).
2. **Phân loại theo độ tương đồng:** Dùng mô hình CNN **MobileNetV2** (pre-trained) trích xuất vector đặc trưng, lưu ra `vectors.npy` và phân cụm phân cấp (`AgglomerativeClustering` với khoảng cách Cosine) thành các thư mục `Group_0`, `Group_1`, ...
3. **Kết hợp cả thời gian và độ tương đồng:** Phân loại theo ngày trước, sau đó phân cụm các ảnh tương đồng bên trong từng thư mục ngày.

## Cấu trúc thư mục

```text
Xulyanh/
├── docs/
│   ├── report.pdf          # Báo cáo bài tập lớn
│   └── slides.pdf          # Slide thuyết trình
├── src/
│   ├── __init__.py
│   ├── dauvao.py           # Kiểm tra đường dẫn, sao chép và lọc ảnh hợp lệ
│   ├── thoigian.py         # Trích xuất thời gian (EXIF / mtime) và gom thư mục theo ngày
│   ├── vector.py           # Trích xuất vector đặc trưng bằng MobileNetV2
│   └── phancum.py          # Phân cụm ảnh bằng Agglomerative Clustering & Cosine Similarity
├── .gitignore
├── main.py                 # Điểm khởi chạy chương trình
├── README.md
└── requirements.txt
```

## Công nghệ sử dụng

- **Ngôn ngữ:** Python 3
- **Xử lý ảnh & dữ liệu:** Pillow, NumPy
- **Học sâu & Phân cụm:** PyTorch, Torchvision (`MobileNetV2`), scikit-learn (`AgglomerativeClustering`, `cosine_similarity`)

## Cài đặt và sử dụng

1. Cài đặt các thư viện cần thiết:

```bash
pip install -r requirements.txt
```

2. Chạy chương trình:

```bash
python main.py
```

3. Nhập đường dẫn tới thư mục chứa ảnh và chọn chế độ xử lý (`1`, `2` hoặc `3`). Kết quả được lưu trong thư mục `<tên_thư_mục>_output` nằm cùng cấp với thư mục gốc.
