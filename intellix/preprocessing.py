import cv2
import numpy as np
from typing import Tuple

class ImagePreprocessor:
    def __init__(self, image_size: Tuple[int, int] = (224, 224)):
        self.image_size = image_size

    def resize_image(self, image: np.ndarray) -> np.ndarray:
        return cv2.resize(image, self.image_size)

    def normalize_image(self, image: np.ndarray) -> np.ndarray:
        return image / 255.0

    def preprocess_image(self, image: np.ndarray) -> np.ndarray:
        resized_image = self.resize_image(image)
        normalized_image = self.normalize_image(resized_image)
        return normalized_image