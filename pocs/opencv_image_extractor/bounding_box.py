from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

# Load your image
image = Image.open("pocs\multimodal_parsers\gemma-parser\page_1.png")
image = np.array(image)
# Example list of bounding boxes: [x1, y1, x2, y2]
boxes = [
    [416, 114, 568, 144],
]

for (x1, y1, x2, y2) in boxes:
    plt.gca().add_patch(plt.Rectangle((x1, y1), x2-x1, y2-y1,
                                      fill=False, color='lime', linewidth=2))

plt.imshow(image)
plt.axis("off")
plt.show()