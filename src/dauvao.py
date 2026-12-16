import os
import shutil
def get_valid_directory():
    while True:
        directory = input("Nhập đường dẫn tới thư mục chứa ảnh: ").strip()
        if os.path.isdir(directory):
            print("Đường dẫn hợp lệ.")
            return directory
        else:
            print("Đường dẫn không hợp lệ. Vui lòng nhập lại.")
def copy_input_directory(directory):
    base_dir = os.path.dirname(directory.rstrip("/\\"))
    folder_name = os.path.basename(directory.rstrip("/\\"))
    output_directory = os.path.join(base_dir, folder_name + "_output")
    if os.path.exists(output_directory):
        shutil.rmtree(output_directory)
    shutil.copytree(directory, output_directory, dirs_exist_ok=True)
    return output_directory
def filter_images(directory):
    valid_extensions = ['.jpg', '.jpeg', '.png']
    files = os.listdir(directory)
    for file in files:
        file_path = os.path.join(directory, file)
        if os.path.isfile(file_path):
            if any(file.lower().endswith(ext) for ext in valid_extensions):
                print(f"Ảnh hợp lệ: {file}")
            else:
                print(f"Tệp không hợp lệ, đang xóa: {file}")
                os.remove(file_path)
    print(f"Lọc hoàn tất! ")