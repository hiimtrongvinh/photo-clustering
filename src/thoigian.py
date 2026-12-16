import os
from PIL import Image
from PIL.ExifTags import TAGS
import shutil
from datetime import datetime
def extract_datetime(image_path):
    try:
        with Image.open(image_path) as img:
            exif_data = img._getexif()
            if exif_data is not None:
                for tag, value in exif_data.items():
                    decoded_tag = TAGS.get(tag, tag)
                    if decoded_tag == "DateTimeOriginal":
                        return datetime.strptime(value, "%Y:%m:%d %H:%M:%S")
        file_time = os.path.getmtime(image_path)
        return datetime.fromtimestamp(file_time)
    except Exception as e:
        print(f"Lỗi khi đọc thông tin thời gian cho ảnh {image_path}: {e}")
        return None
def organize_images_by_date(directory):
    files = os.listdir(directory)
    for file in files:
        file_path = os.path.join(directory, file)
        if os.path.isfile(file_path):
            image_datetime = extract_datetime(file_path)
            if image_datetime:
                date_folder = image_datetime.strftime("%Y-%m-%d")
                output_folder = os.path.join(directory, date_folder)
                if not os.path.exists(output_folder):
                    os.makedirs(output_folder)
                shutil.move(file_path, os.path.join(output_folder, file))
                print(f"Di chuyển {file} vào thư mục {date_folder}")
            else:
                unknown_folder = os.path.join(directory, "Khong_ro_thoi_gian")
                if not os.path.exists(unknown_folder):
                    os.makedirs(unknown_folder)
                shutil.move(file_path, os.path.join(unknown_folder, file))
                print(f"Di chuyển {file} vào thư mục Không rõ thời gian")