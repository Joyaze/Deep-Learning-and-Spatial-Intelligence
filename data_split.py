'''
    对原始数据集进行划分，分成训练集、验证集和测试集，比例为0.8,0.1,0.1
'''

import random
import shutil
from pathlib import Path

root = Path("EuroSAT_RGB")
split_root = Path("EuroSAT_split")

random.seed(42)

for class_dir in root.iterdir():
    class_name = class_dir.name
    images = [p for p in class_dir.iterdir()]
    random.shuffle(images)

    total = len(images)
    splits = {
        "train":images[:int(total * 0.8)],
        "val":images[int(total * 0.8):int(total * 0.9)],
        "test":images[int(total * 0.9):]
    }

    for split_name,split_images in splits.items():
        split_class_dir = split_root/split_name/class_name
        # 确保目标文件夹存在，如果不存在自动创建
        split_class_dir.mkdir(parents = True,exist_ok=True)

        for img_path in split_images:
            shutil.copy2(img_path,split_class_dir/img_path.name)