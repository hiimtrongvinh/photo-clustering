import os
import numpy as np
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics.pairwise import cosine_similarity

def load_features(directory):
    features_file = os.path.join(directory, "vectors.npy")
    if not os.path.exists(features_file):
        print(f"Không tìm thấy file vector đặc trưng tại {directory}")
        return None, None
    feature_data = np.load(features_file, allow_pickle=True).item()
    images = list(feature_data.keys())
    features = np.array(list(feature_data.values()))
    return images, features

def cluster_images(images, features, directory):
    if len(features) < 2:
        print(f"Không đủ ảnh để phân cụm tại {directory}")
        return
    similarity_matrix = cosine_similarity(features)
    distance_matrix = 1 - similarity_matrix
    clustering_model = AgglomerativeClustering(
        n_clusters=None,
        distance_threshold=1,
        metric='precomputed',
        linkage='average'
    )
    labels = clustering_model.fit_predict(distance_matrix)
    for cluster_id in np.unique(labels):
        group_folder = os.path.join(directory, f"Group_{cluster_id}")
        if not os.path.exists(group_folder):
            os.makedirs(group_folder)
        for idx, label in enumerate(labels):
            if label == cluster_id:
                source_path = os.path.join(directory, images[idx])
                target_path = os.path.join(group_folder, images[idx])
                os.rename(source_path, target_path)
        print(f"Đã tạo thư mục Group_{cluster_id} với các ảnh tương đồng.")

def process_clustering(directory):
    folders = [folder for folder in os.listdir(directory) if os.path.isdir(os.path.join(directory, folder))]
    if folders:
        for folder in folders:
            folder_path = os.path.join(directory, folder)
            images, features = load_features(folder_path)
            if images and features is not None:
                cluster_images(images, features, folder_path)
    else:
        images, features = load_features(directory)
        if images and features is not None:
            cluster_images(images, features, directory)