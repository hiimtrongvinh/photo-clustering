import os
import numpy as np
from PIL import Image
import torch
from torchvision import models, transforms
from torchvision.models import MobileNet_V2_Weights
_model = None
_transform = None


def _get_model():
    """Khởi tạo và cache mô hình MobileNetV2 cùng pipeline tiền xử lý khi cần."""
    global _model, _transform
    if _model is None:
        mobilenet = models.mobilenet_v2(weights=MobileNet_V2_Weights.DEFAULT)
        mobilenet.eval()
        _model = mobilenet.features
        _transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ])
    return _model, _transform


def extract_features(image_path):
    try:
        model, transform = _get_model()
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


def _extract_folder_features(target_dir):
    images = [img for img in os.listdir(target_dir) if img.lower().endswith(('.jpg', '.jpeg', '.png'))]
    if not images:
        print(f"Không tìm thấy ảnh nào trong thư mục {target_dir}")
        return
    feature_data = {}
    for image in images:
        image_path = os.path.join(target_dir, image)
        features = extract_features(image_path)
        if features is not None:
            feature_data[image] = features
            print(f"Đã trích xuất vector đặc trưng cho ảnh: {image}")
    if feature_data:
        output_file = os.path.join(target_dir, "vectors.npy")
        np.save(output_file, feature_data)
        print(f"Đã lưu vector đặc trưng vào file: {output_file}")
    else:
        print(f"Không có vector đặc trưng nào được trích xuất trong thư mục {target_dir}")


def process_features(directory):
    target_dirs = [
        os.path.join(directory, folder)
        for folder in os.listdir(directory)
        if os.path.isdir(os.path.join(directory, folder))
    ]
    if not target_dirs:
        target_dirs = [directory]

    for target_dir in target_dirs:
        _extract_folder_features(target_dir)