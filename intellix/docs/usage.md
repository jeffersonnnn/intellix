# Getting Started with Intellix
The intellix library is a lightweight machine learning library for image classification and object detection.
## Installation
To install the library, run `pip install intellix`.
## Example Usage
Here is an example of how to use the library for image classification:
```python
from intellix.preprocessing import resize
from intellix.utils import load_image
image = load_image('image.jpg')
resized_image = resize(image, (256, 256))
```
## Preprocessing and Object Detection
For more information on image preprocessing and object detection, see the [preprocessing](preprocessing.md) and [object detection](object_detection.md) documentation.