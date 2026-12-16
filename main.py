from src.dauvao import get_valid_directory, copy_input_directory, filter_images
from src.thoigian import organize_images_by_date
from src import vector
from src import phancum
import time
def main():
    directory = get_valid_directory()
    output_directory = copy_input_directory(directory)
    filter_images(output_directory)
    print("\nChọn chế độ xử lý:")
    print("1. Chỉ phân loại theo thời gian")
    print("2. Chỉ phân loại theo độ tương đồng")
    print("3. Phân loại theo cả thời gian và độ tương đồng")
    mode = input("Nhập lựa chọn (1, 2 hoặc 3): ").strip()
    start_time = time.time()
    if mode == "1":
        organize_images_by_date(output_directory)
    elif mode == "2":
        vector.process_features(output_directory)
        phancum.process_clustering(output_directory)
    elif mode == "3":
        organize_images_by_date(output_directory)
        vector.process_features(output_directory)
        phancum.process_clustering(output_directory)
    else:
        print("Lựa chọn không hợp lệ.")
        return
    end_time = time.time()
    print(f"Thời gian xử lý toàn bộ chương trình: {end_time - start_time:.2f} giây")
    print("Kết quả đã lưu trong thư mục:", output_directory)
if __name__ == "__main__":
    main()