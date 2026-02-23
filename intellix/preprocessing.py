from PIL import Image
from torchvision import transforms

class ImagePreprocessor:
    def __init__(self, size: int = 256, mean: float = 0.5, std: float = 0.5):
        self.size = size
        self.mean = mean
        self.std = std
        self.transform = transforms.Compose([
            transforms.Resize(size),
            transforms.CenterCrop(size),
            transforms.ToTensor(),
            transforms.Normalize(mean, std)
        ])

    def preprocess(self, image: Image):
        return self.transform(image)