import os
import numpy as np
from PIL import Image
import torch
from torchvision import models, transforms
from torchvision.models import MobileNet_V2_Weights
model = models.mobilenet_v2(weights=MobileNet_V2_Weights.DEFAULT)
model.eval()
model = model.features
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])
def extract_features(image_path):
    try:
        image = Image.open(image_path).convert('RGB')
        image = transform(image).unsqueeze(0)
        with torch.no_grad():
            features = model(image)
            features = features.mean([2, 3])
            features = features.squeeze().numpy()
        return features
    except Exception as e:
        print(f"Lỗi khi trích xuất vector đặc trưng cho ảnh {image_path}: {e}")
        return None

def process_features(directory):
    folders = [folder for folder in os.listdir(directory) if os.path.isdir(os.path.join(directory, folder))]
    if folders:
        for folder in folders:
            folder_path = os.path.join(directory, folder)
            images = [img for img in os.listdir(folder_path) if img.lower().endswith(('.jpg', '.jpeg', '.png'))]
            if not images:
                print(f"Không tìm thấy ảnh nào trong thư mục {folder_path}")
                continue
            feature_data = {}
            for image in images:
                image_path = os.path.join(folder_path, image)
                features = extract_features(image_path)
                if features is not None:
                    feature_data[image] = features
                    print(f"Đã trích xuất vector đặc trưng cho ảnh: {image}")
            if feature_data:
                output_file = os.path.join(folder_path, "vectors.npy")
                np.save(output_file, feature_data)
                print(f"Đã lưu vector đặc trưng vào file: {output_file}")
            else:
                print(f"Không có vector đặc trưng nào được trích xuất trong thư mục {folder_path}")
    else:
        images = [img for img in os.listdir(directory) if img.lower().endswith(('.jpg', '.jpeg', '.png'))]
        if not images:
            print(f"Không tìm thấy ảnh nào trong thư mục {directory}")
            return
        feature_data = {}
        for image in images:
            image_path = os.path.join(directory, image)
            features = extract_features(image_path)
            if features is not None:
                feature_data[image] = features
                print(f"Đã trích xuất vector đặc trưng cho ảnh: {image}")
        if feature_data:
            output_file = os.path.join(directory, "vectors.npy")
            np.save(output_file, feature_data)
            print(f"Đã lưu vector đặc trưng vào file: {output_file}")
        else:
            print(f"Không có vector đặc trưng nào được trích xuất trong thư mục {directory}")